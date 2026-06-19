odoo.define('library.total_cost_report_print', function (require) {
    'use strict';

    var ReportAction = require('report.client_action');

    ReportAction.include({
        on_click_print: function (ev) {
            if (this.report_name === 'library.report_total_cost_summary') {
                if (ev) {
                    ev.preventDefault();
                    ev.stopPropagation();
                }
                if (this.iframe && this.iframe.contentWindow) {
                    this.iframe.contentWindow.focus();
                    this.iframe.contentWindow.print();
                }
                return Promise.resolve();
            }
            return this._super.apply(this, arguments);
        },
    });
});
