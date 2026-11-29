/* Use a shared page size for growing CR and problem-ticket catalogs. */
"use strict";
jQuery(document).on('init.dt', function (event, settings) {
    const table = settings.nTable;
    if (!table.classList.contains('catalog-table')) return;
    const api = new jQuery.fn.dataTable.Api(settings);
    const sizes = [10, 20, 50, 100, -1];
    const labels = ['10', '20', '50', '100', 'All'];
    settings.aLengthMenu = [sizes, labels];
    const select = api.table().container().querySelector('.dataTables_length select');
    if (select) select.replaceChildren(...sizes.map((size, index) => new Option(labels[index], String(size))));
    api.page.len(20).draw();
});
