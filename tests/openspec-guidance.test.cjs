const assert = require('node:assert/strict');
const { execFileSync, spawnSync } = require('node:child_process');
const { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } = require('node:fs');
const { tmpdir } = require('node:os');
const { join } = require('node:path');
const test = require('node:test');

const cli = execFileSync('sh', ['-c', 'command -v openspec'], { encoding: 'utf8' }).trim();
const mergeScript = join(__dirname, '../scripts/merge-openspec-guidance.cjs');

function fixture(t, filename, config) {
  const cwd = mkdtempSync(join(tmpdir(), 'verification-guidance-'));
  t.after(() => rmSync(cwd, { recursive: true, force: true }));
  mkdirSync(join(cwd, 'openspec/changes'), { recursive: true });
  mkdirSync(join(cwd, 'openspec/specs'));
  cpSync(join(__dirname, '../assets/workspace/openspec/schemas'), join(cwd, 'openspec/schemas'), {
    recursive: true,
  });
  const path = join(cwd, 'openspec', filename);
  writeFileSync(path, config);
  const options = { cwd, encoding: 'utf8', env: { ...process.env, OPENSPEC_TELEMETRY: '0' } };
  return {
    cwd,
    config: () => readFileSync(path, 'utf8'),
    merge: () => execFileSync(process.execPath, [mergeScript, cli], options),
    tryMerge: () => spawnSync(process.execPath, [mergeScript, cli], options),
    openspec: (...args) => execFileSync(cli, args, options),
  };
}

test('setup guidance is available in OpenSpec tasks, apply, and archive instructions', (t) => {
  const project = fixture(t, 'config.yaml', 'schema: develop-driven\n');
  project.openspec('new', 'change', 'guidance-probe', '--schema', 'develop-driven');
  project.merge();

  function instructions(phase) {
    return JSON.parse(project.openspec('instructions', phase, '--change', 'guidance-probe', '--json'));
  }
  const taskRules = instructions('tasks').rules.join(' ');
  assert.match(taskRules, /testing\/test-cases\.md/);
  assert.match(taskRules, /testing\/test-datas\.md/);
  assert.match(taskRules, /evaluation\/evaluation-plan\.md/);
  for (const phase of ['apply', 'archive']) {
    const guidance = instructions(phase).operationGuidance.join(' ');
    assert.match(guidance, /testing\/test-report\.md/);
    assert.match(guidance, /evaluation\/evaluation-report\.md/);
  }
});

test('setup augments an existing config.yml and is byte-idempotent', (t) => {
  const project = fixture(t, 'config.yml', [
    '# Workspace policy',
    'schema: develop-driven',
    'context: Keep this context',
    'rules: {proposal: ["Local proposal"], tasks: ["Local task"]}',
    'operations:',
    '  apply: {guidance: ["Local apply"]}',
    '  archive: {guidance: ["Local archive"]}',
    '',
  ].join('\n'));
  project.merge();
  const once = project.config();
  for (const value of [
    '# Workspace policy', 'schema: develop-driven', 'Keep this context', 'Local proposal',
    'Local task', 'Local apply', 'Local archive', 'testing/test-cases.md',
  ]) {
    assert.ok(once.includes(value), value);
  }
  assert.ok(!existsSync(join(project.cwd, 'openspec/config.yaml')));
  project.merge();
  assert.equal(project.config(), once);
});

test('setup rejects malformed config and incompatible guidance before saving', (t) => {
  for (const content of [
    'schema: develop-driven\nrules: [\n',
    'schema: develop-driven\noperations: {archive: {guidance: 42}}\n',
  ]) {
    const project = fixture(t, 'config.yaml', content);
    const result = project.tryMerge();
    assert.equal(result.status, 1);
    assert.match(result.stderr, /Cannot merge OpenSpec verification guidance/);
    assert.equal(project.config(), content);
  }
});
