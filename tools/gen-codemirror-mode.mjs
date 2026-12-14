import { readFileSync, writeFileSync } from 'node:fs';

const tokenPath = process.argv[2];
const outputPath = process.argv[3];
if (!tokenPath || !outputPath) {
  console.error('usage: node tools/gen-codemirror-mode.mjs <jvav-tokens.json> <jvav.js>');
  process.exit(2);
}
const tokens = JSON.parse(readFileSync(tokenPath, 'utf8'));
const body = `(function(mod) {
  if (typeof exports === 'object' && typeof module === 'object') mod(require('../../lib/codemirror'));
  else if (typeof define === 'function' && define.amd) define(['../../lib/codemirror'], mod);
  else mod(CodeMirror);
})(function(CodeMirror) {
  const CONTROL = new Set(${JSON.stringify(tokens.control)});
  const OTHER = new Set(${JSON.stringify(tokens.other)});
  const BOOLEANS = new Set(${JSON.stringify(tokens.booleans)});
  const BUILTINS = new Set(${JSON.stringify(tokens.builtins)});
  const OPERATORS = ${JSON.stringify(tokens.operators)};

  CodeMirror.defineMode('jvav', function() {
    return {
      startState: function() { return { expectName: null }; },
      token: function(stream, state) {
        if (stream.eatSpace()) return null;
        if (stream.peek() === '#') { stream.skipToEnd(); return 'comment'; }
        if (stream.peek() === '"' || stream.peek() === "'") {
          const quote = stream.next();
          let escaped = false;
          while (!stream.eol()) {
            const ch = stream.next();
            if (escaped) { escaped = false; continue; }
            if (ch === '\\\\') { escaped = true; continue; }
            if (ch === quote) break;
          }
          return 'string';
        }
        if (stream.match(/^(?:0[xX][0-9a-fA-F_]+|\\d[\\d_]*(?:\\.[\\d_]+)?(?:[eE][+-]?[\\d_]+)?)/)) return 'number';
        if (stream.match(/^[\\p{L}_][\\p{L}\\p{N}_]*/u)) {
          const word = stream.current();
          if (state.expectName) { state.expectName = null; return 'def'; }
          if (BOOLEANS.has(word)) return 'atom';
          if (CONTROL.has(word)) return 'keyword';
          if (OTHER.has(word)) {
            if (word === 'def' || word === 'class') state.expectName = word;
            return 'keyword';
          }
          if (OPERATORS.includes(word)) return 'operator';
          if (BUILTINS.has(word)) return 'builtin';
          return 'variable';
        }
        for (const op of [...OPERATORS].sort((a, b) => b.length - a.length)) {
          if (stream.match(op)) return 'operator';
        }
        if (stream.match(/^[(){}\\[\\]:,.;]/)) return 'punctuation';
        stream.next();
        return null;
      }
    };
  });
  CodeMirror.defineMIME('text/x-jvav', 'jvav');
});
`;
writeFileSync(outputPath, body, 'utf8');
console.log(`mode=${outputPath} builtins=${tokens.builtins.length}`);
