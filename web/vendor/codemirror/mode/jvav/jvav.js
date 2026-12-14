(function(mod) {
  if (typeof exports === 'object' && typeof module === 'object') mod(require('../../lib/codemirror'));
  else if (typeof define === 'function' && define.amd) define(['../../lib/codemirror'], mod);
  else mod(CodeMirror);
})(function(CodeMirror) {
  const CONTROL = new Set(["fi","esle","elihw","rof","yrt","tpecxe","ni","ton","nruter","if","else","elif","for","while","try","except","in","not","return","break","continue","pass","raise","with","as","from","lambda"]);
  const OTHER = new Set(["def","class","import","plugin","global","nonlocal","assert","del","yield","async","await"]);
  const BOOLEANS = new Set(["eurT","eslaF","True","False","None"]);
  const BUILTINS = new Set(["tnirp","tupni","nel","egnar","rts","tni","taolf","mus","xam","nim","sba","reppu","rewol","tlihs","nioj","dneppa","pop","tsort","esrever","edoN","tliF","epyt","tsil","tcid","tcef","txet","gnirts","bo","jbo","tes","llits","tliB","etucexe","eval","mrofsnart","ppa","naem","nidean","tropmi","txeTdaer","txeTetirW","stsixE","elif_sI","rid_sI","riDtsiL","riDetaerc","elificedn","sirrusneniB","spmudnosj","sdaolnosj","elif_625ah","diu4","won_tcU","evres_ptth","esnopser_nosj","tiaw","pot_evres","kcol_elif","kcolnu","etirW_citoma"]);
  const OPERATORS = ["==","!=","<=",">=","**","//","->",":=","+","-","*","/","%","=","<",">","&","|","^","~","and","or","is"];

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
            if (ch === '\\') { escaped = true; continue; }
            if (ch === quote) break;
          }
          return 'string';
        }
        if (stream.match(/^(?:0[xX][0-9a-fA-F_]+|\d[\d_]*(?:\.[\d_]+)?(?:[eE][+-]?[\d_]+)?)/)) return 'number';
        if (stream.match(/^[\p{L}_][\p{L}\p{N}_]*/u)) {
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
        if (stream.match(/^[(){}\[\]:,.;]/)) return 'punctuation';
        stream.next();
        return null;
      }
    };
  });
  CodeMirror.defineMIME('text/x-jvav', 'jvav');
});
