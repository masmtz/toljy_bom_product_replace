# -*- coding:utf-8 -*-


from odoo import api, fields, models, _


class ProductReplaceWizard(models.TransientModel):
    _name = "product.replace.wizard"
    _description = "Wizard Reemplazo de componente"

    name = fields.Char(string="Nombre")
    search_type = fields.Selection(
        [
            ("rep", "Buscar y Reemplazar"),
            ("del", "Buscar y Eliminar"),
            ("add", "Agregar nuevo componente"),
        ],
        string="Opciones",
        default="rep",
    )
    replace_options = fields.Selection(
        [
            ("ldm", "LdM's seleccionadas"),
            ("gen", "Todas las LdM's"),
        ],
        string="Buscar en",
        default="gen",
    )
    bom_ids = fields.Many2many("mrp.bom", string="Listas de materiales")
    old_prod = fields.Many2one("product.product", string="Producto a encontrar")
    new_prod = fields.Many2one("product.product", string="Producto nuevo")
    msg = fields.Char()
    change_qty = fields.Boolean(string="Definir cantidad")
    new_qty = fields.Float(string="Cantidad", default=0.00)

    @api.onchange("replace_options", "search_type")
    def onchange_replace_options(self):
        if self.search_type == "rep":
            if self.replace_options == "ldm":
                self.msg = "Asegurese de seleccionar las LdM's donde desea reemplazar el componente."
            else:
                self.msg = "Se reemplazará el componente en todas las LdM's donde se encuentre."
        elif self.search_type == "del":
            if self.replace_options == "ldm":
                self.msg = "Asegurese de seleccionar las LdM's donde desea eliminar el componente."
            else:
                self.msg = (
                    "Se eliminará el componente en todas las LdM's donde se encuentre."
                )
        elif self.search_type == "add":
            self.change_qty = True
            if self.replace_options == "ldm":
                self.msg = "Asegurese de seleccionar las LdM's donde desea agregará el componente."
            else:
                self.msg = "Se agregará el componente en todas las LdM's."

    def replace_button(self):
        bom_ids = self.env["mrp.bom"].search([(1, "=", 1)])

        if self.replace_options == "ldm":
            bom_ids = self.bom_ids

        for bom in bom_ids:
            if self.search_type == "add":
                bom.write(
                    {
                        "bom_line_ids": [
                            (
                                0,
                                0,
                                {
                                    "product_id": self.new_prod.id,
                                    "product_qty": self.new_qty,
                                },
                            )
                        ],
                    }
                )
            else:
                for line in bom.bom_line_ids:
                    if line.product_id.id == self.old_prod.id:
                        if self.search_type == "rep":
                            if self.change_qty:
                                line.write(
                                    {
                                        "product_id": self.new_prod.id,
                                        "product_qty": self.new_qty,
                                    }
                                )
                            else:
                                line.write({"product_id": self.new_prod.id})

                        if self.search_type == "del":
                            line.unlink()
