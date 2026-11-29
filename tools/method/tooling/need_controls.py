"""Enable page-wide metadata controls using the imported local method assets."""
def configure_catalog_navigation(app, config):
    """Keep growing record collections out of the default RTD sidebar."""
    if config.html_theme == 'sphinx_rtd_theme':
        config.html_theme_options.setdefault('includehidden', False)


def setup(app):
    app.add_js_file('need-controls.js')
    app.add_js_file('catalog-tables.js')
    app.connect('config-inited', configure_catalog_navigation)
    app.add_css_file('need-controls.css')
    return {'version': '1.1', 'parallel_read_safe': True, 'parallel_write_safe': True}
