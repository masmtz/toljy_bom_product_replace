# -*- coding:utf-8 -*-

{
    "name": "Reemplazar componentes en LdM",
    "version": "1.0",
    "author": "Samuel Mtz.",
    "category": "Manufacturing",
    "license": "LGPL-3",
    "summary": "Este módulo agrega un wizard que permite cambiar componentes de las Listas de Materiales.",
    "description": """
        Este módulo agrega un wizard que permite cambiar componentes de las Listas de Materiales.
    """,
    "depends": ["base", "product", "mrp"],
    "data": [
        "security/groups.xml",
        "security/ir.model.access.csv",
        "wizard/product_replace_wizard_view.xml",
    ],
}
