// Usage: NODE_PATH=$(npm root -g) node audit-release-types.cjs candidate.html [baseline.html]
const ts=require('typescript'),fs=require('fs'),os=require('os'),path=require('path');
const extract=p=>fs.readFileSync(p,'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'cw-audit-'));try{
const file=path.join(dir,'app.js');const src=extract(process.argv[2]);fs.writeFileSync(file,src);
const program=ts.createProgram([file],{allowJs:true,checkJs:true,noEmit:true,strict:true,noUnusedLocals:true,noUnusedParameters:true,target:ts.ScriptTarget.ES2022,lib:['lib.es2022.d.ts','lib.dom.d.ts','lib.dom.iterable.d.ts']});
const sf=program.getSourceFile(file), checker=program.getTypeChecker();const diagnostics=ts.getPreEmitDiagnostics(program);let any=[],assertions=[];
function visit(n){if(ts.isIdentifier(n)&&checker.getTypeAtLocation(n).flags&ts.TypeFlags.Any) any.push([sf.getLineAndCharacterOfPosition(n.getStart()).line+1,n.getText()]);if(ts.isParenthesizedExpression(n)&&ts.getJSDocType(n)) assertions.push(n.getText().slice(0,100));ts.forEachChild(n,visit)}visit(sf);
console.log('TypeScript',ts.version,'diagnostics',diagnostics.length,'any identifiers',any.length);if(any.length)console.log(any);if(diagnostics.length)console.log(ts.formatDiagnosticsWithColorAndContext(diagnostics,{getCanonicalFileName:x=>x,getCurrentDirectory:()=>dir,getNewLine:()=> '\n'}));
const casts=[...src.matchAll(/\/\*\*\s*@type\s*\{[^\n]*?\}\s*\*\/\s*\(/g)];console.log('Inline JSDoc assertions',casts.length);
const suppress=/\/\/\s*@ts-(?:ignore|nocheck|expect-error)|\/\*\s*@ts-(?:ignore|nocheck|expect-error)/.test(src);console.log('Suppression directives',suppress);let same=true;
if(process.argv[3]){const normalize=s=>ts.createPrinter({removeComments:true}).printFile(ts.createSourceFile('app.js',s.replace(/const APP_VERSION = '[^']+'/ ,"const APP_VERSION = 'VERSION'"),ts.ScriptTarget.ES2022,true,ts.ScriptKind.JS));same=normalize(src)===normalize(extract(process.argv[3]));console.log('Executable source identical except version:',same);}
if(any.length||diagnostics.length||suppress||!same)process.exitCode=1;
}finally{fs.rmSync(dir,{recursive:true,force:true})}
