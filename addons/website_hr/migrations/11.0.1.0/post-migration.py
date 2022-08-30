# Copyright 2018 Tecnativa - Vicent Cubells
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from openupgradelib import openupgrade


@openupgrade.migrate(use_env=False)
def migrate(cr, version):
    openupgrade.load_data(
        cr, 'website_hr', 'migrations/11.0.1.0/noupdate_changes.xml',
    )
    # Insert the stanza that fetches employees inline
    openupgrade.logged_query(
        cr,
        """
        update ir_ui_view iuv
        set arch_db =
        replace(
             arch_db,
             '<div class="col-sm-12 text-center" t-if="len(employees)"',
             concat(
             E'<t t-set="is_publisher" t-value="request.env[''res.users'']',
             E'.has_group(''website.group_website_publisher'')" />\n',
             E'      <t t-set="employees_domain" t-value="[] if is_publisher ',
             E'else [(''website_published'', ''='', True)]" />\n',
             E'      <t t-set="employees" t-value="request.env',
             E'[''hr.employee''].search(employees_domain)" />\n',
             E'      <div class="col-sm-12 text-center" t-if="len(employees)"')
        )
        from ir_model_data imd
        where imd.res_id = iuv.id
            and imd.module = 'website_hr'
            and imd.name = 'aboutus'
            and imd.noupdate;
        """
    )
