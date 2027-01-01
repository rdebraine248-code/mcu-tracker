// Each theme's own word for what it keeps to itself, everywhere, and the Log's rows on one line (owner, 1 January 2027: "Classified is not the appropriate word for other themes as well"; "It wraps because of the rating"). The work is in themes/check/words.js.
// node tests/ct96.js DIR/index.html [theme ...]
const { spawnSync } = require('child_process'), path = require('path'), A = process.argv.slice(3), T = A.length ? A : ['shield', 'hydra', 'mystic', 'wakanda', 'tva', 'ff'];
process.exit(spawnSync(process.execPath, [path.join(__dirname, '../themes/check/words.js'), process.env.ROOT || path.dirname(path.resolve(process.argv[2])), ...T], { stdio: 'inherit' }).status);
