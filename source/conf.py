# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Apuntes de Progamación Orientada a Objetos'
copyright = '2026, Mario García Valdez'
author = 'Mario García Valdez'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['sphinx_copybutton','sphinx_new_tab_link']

copybutton_prompt_text = r">>>|\.\.\."
copybutton_prompt_is_regexp = True

templates_path = ['_templates']
exclude_patterns = []

html_theme = 'sphinx_book_theme'
html_static_path = ['_static']


language = 'es-mx'

