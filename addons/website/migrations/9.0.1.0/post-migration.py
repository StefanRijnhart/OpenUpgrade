# -*- coding: utf-8 -*-
# Copyright 2016 Tecnativa - Pedro M. Baeza <pedro.baeza@tecnativa.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from openupgradelib import openupgrade
from openerp.modules.registry import RegistryManager


def insert_footer_id(env):
    openupgrade.logged_query(
        env.cr,
        """
        update ir_ui_view uiv
        set arch_db = replace(
            arch_db,
            '<div class="container hidden-print">',
            '<div id="footer" class="container hidden-print">')
        from ir_model_data imd
        where imd.model = 'ir.ui.view'
            and imd.module = 'website'
            and imd.name = 'footer_default'
            and imd.noupdate
            and imd.res_id = uiv.id;
        """)


def migrate_translations(env):
    openupgrade.logged_query(
        env.cr,
        """
        update ir_translation
        set module = 'website',
            name = 'ir.ui.view,arch_db',
            state = 'translated',
            type = 'model'
        where module is null
            and name = 'website'
            and type = 'view'
            and src != value;
        """
    )


@openupgrade.migrate(use_env=True)
def migrate(env, version):
    pool = RegistryManager.get(env.cr.dbname)
    openupgrade.set_defaults(
        env.cr, pool, {'website': [('cdn_filters', None)]}, use_orm=True,
    )
    openupgrade.load_data(
        env.cr, 'website', 'migrations/9.0.1.0/noupdate_changes.xml',
    )
    # Remove action from main website backend menu
    env.ref("website.menu_website_configuration").action = False
    insert_footer_id(env)
    migrate_translations(env)
