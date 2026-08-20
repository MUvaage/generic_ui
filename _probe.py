import panel as pn, panel_material_ui as pmui
pn.extension()
p = pmui.Page(main=['# hi'], title='t')
print('has _repr_mimebundle_:', hasattr(p, '_repr_mimebundle_'))
print('dark_theme default:', p.dark_theme)
m = p.get_root()
print('root model:', type(m).__name__)
print('config.theme:', pn.config.theme)
