window.MathJax = {
  tex: {
    inlineMath: [["$", "$"]],
    displayMath: [["$$", "$$"]],
    macros: {
      dd: "\\mathrm{d}",
      HS: "\\mathrm{HS}",
      ex: "\\mathrm{ex}"
    }
  },
  options: {
    ignoreHtmlClass: ".*",
    processHtmlClass: "math"
  }
};
