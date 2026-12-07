const ts = require(process.argv[2]);
const file = process.argv[3];
const program = ts.createProgram([file], {allowJs:true, checkJs:true, strict:true, noEmit:true, target:ts.ScriptTarget.ES2022});
const checker = program.getTypeChecker();
const source = program.getSourceFile(file);
if (!source) throw Error('Missing source');
let count=0, failures=0;
function visit(node) {
  if (ts.isIdentifier(node)) {
    count++;
    if (checker.getTypeAtLocation(node).flags & ts.TypeFlags.Any) {
      console.error('Direct any:',node.text); failures++;
    }
  }
  ts.forEachChild(node,visit);
}
visit(source);
console.log(`${count} identifiers; ${failures} direct any types`);
process.exitCode = failures || !count ? 1 : 0;
