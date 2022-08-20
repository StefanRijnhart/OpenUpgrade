# Copyright 2022 Opener B.V. <stefan@opener.amsterdam>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
from openupgradelib import openupgrade


@openupgrade.migrate(use_env=False)
def migrate(cr, version):
    """ Adapt to modified key name in evaluation context """
    openupgrade.logged_query(
        cr,
        """
        update ir_ui_view iuv
        set arch_db =
        replace(
            replace(arch_db, 'len(employee_ids)', 'len(employees)'),
            '"employee_ids"', '"employees"'
        )
        from ir_model_data imd
        where imd.res_id = iuv.id
            and imd.module = 'website_hr'
            and imd.name = 'aboutus'
            and imd.noupdate;
        """
    )
