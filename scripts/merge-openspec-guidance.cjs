const {
  existsSync, mkdtempSync, readFileSync, realpathSync, renameSync, rmSync, statSync, writeFileSync,
} = require('node:fs');
const { createRequire } = require('node:module');
const { dirname, isAbsolute, join, relative, sep } = require('node:path');

const guidancePaths = [
  ['rules', 'tasks'],
  ['operations', 'apply', 'guidance'],
  ['operations', 'archive', 'guidance'],
];

function mergeGuidance(openspecExecutable) {
  // Use the parser shipped with the npm-installed OpenSpec CLI.
  const { isMap, isScalar, isSeq, parseDocument } = createRequire(realpathSync(openspecExecutable))('yaml');
  const configPath = realpathSync(existsSync('openspec/config.yaml') ? 'openspec/config.yaml' : 'openspec/config.yml');
  const relativePath = relative(process.cwd(), configPath);
  if (isAbsolute(relativePath) || relativePath.split(sep)[0] === '..') {
    throw new Error('The config must resolve inside the control worktree.');
  }

  const defaults = parseDocument(readFileSync(join(__dirname, '../assets/workspace/openspec/config.yaml'), 'utf8'));
  const config = parseDocument(readFileSync(configPath, 'utf8'));
  for (const document of [defaults, config]) {
    if (document.errors.length) throw document.errors[0];
    if (!isMap(document.contents)) throw new Error('Expected a YAML mapping.');
  }

  let changed = false;
  for (const keys of guidancePaths) {
    for (let depth = 1; depth < keys.length; depth++) {
      const parentKeys = keys.slice(0, depth);
      if (config.hasIn(parentKeys) && !isMap(config.getIn(parentKeys))) {
        throw new Error(`${parentKeys.join('.')} must be a mapping.`);
      }
    }
    if (!config.hasIn(keys)) config.setIn(keys, []);
    const entries = config.getIn(keys);
    if (!isSeq(entries) || entries.items.some((item) => !isScalar(item) || typeof item.value !== 'string')) {
      throw new Error(`${keys.join('.')} must be a list of strings.`);
    }

    for (const { value } of defaults.getIn(keys).items) {
      if (entries.items.some((item) => item.value === value)) continue;
      config.addIn(keys, value);
      changed = true;
    }
  }
  if (!changed) return 'already present';

  const tempDir = mkdtempSync(join(dirname(configPath), '.verification-guidance-'));
  try {
    const staged = join(tempDir, 'config');
    writeFileSync(staged, config.toString({ lineWidth: 0 }), { mode: statSync(configPath).mode });
    renameSync(staged, configPath);
  } finally {
    rmSync(tempDir, { recursive: true, force: true });
  }
  return 'merged';
}

try {
  const result = mergeGuidance(process.argv[2]);
  console.log(`OpenSpec verification guidance: ${result}`);
} catch (error) {
  console.error(`Cannot merge OpenSpec verification guidance: ${error.message}`);
  process.exitCode = 1;
}
