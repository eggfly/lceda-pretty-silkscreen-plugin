"use strict";
var edaEsbuildExportName = (function() {
    var exports = {};

    function activate() {}

    function createPrettySilkscreen() {
        eda.sys_IFrame.openIFrame('/iframe/index.html', 400, 620, 'pretty-silkscreen-dialog');
    }

    exports.activate = activate;
    exports.createPrettySilkscreen = createPrettySilkscreen;

    return exports;
})();
