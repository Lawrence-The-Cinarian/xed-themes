import json, pathlib

p = pathlib.Path("themes/github/theme.json")
data = json.loads(p.read_text())

dark = [
    ("comment", "#8b949e", "italic"),
    ("keyword, storage, storage.type, storage.modifier", "#ff7b72", "italic"),
    ("keyword.control, keyword.other", "#f97583", "italic"),
    ("entity.name.type, entity.name.class, entity.name.struct, entity.name.enum, entity.name.trait, support.type, support.class", "#79c0ff", ""),
    ("entity.name.function, entity.name.function.call, support.function, meta.function-call", "#d2a8ff", ""),
    ("support.macro, entity.name.function.macro, meta.macro, variable.macro", "#7ee787", "italic"),
    ("entity.name.namespace, entity.name.module, support.namespace", "#ffa657", ""),
    ("variable.language.self, variable.language.this, constant.language", "#ff7b72", "italic"),
    ("storage.modifier.lifetime, entity.name.lifetime, variable.lifetime", "#e3b341", "italic"),
    ("meta.attribute, entity.other.attribute-name, punctuation.definition.attribute", "#d29922", "italic"),
    ("variable.parameter, meta.parameter", "#e3b341", "italic"),
    ("variable.other.property, support.type.property-name, meta.property", "#79c0ff", ""),
    ("string", "#a5d6ff", ""),
    ("constant.numeric, constant.character", "#ffa657", ""),
    ("keyword.operator, punctuation.accessor", "#56d4dd", ""),
    ("variable, entity.name.section", "#e6edf3", ""),
]

light = [
    (s, c.replace("#ff7b72","#cf222e").replace("#79c0ff","#0550ae")
         .replace("#d2a8ff","#8250df").replace("#7ee787","#116329")
         .replace("#a5d6ff","#0a3069").replace("#e6edf3","#24292f"), f)
    for s, c, f in dark
]

def rules(items):
    out = []
    for scope, color, style in items:
        settings = {"foreground": color}
        if style:
            settings["fontStyle"] = style
        out.append({"scope": scope, "settings": settings})
    return out

data["dark"]["tokenColors"] = rules(dark)
data["light"]["tokenColors"] = rules(light)
p.write_text(json.dumps(data, indent=4))

m = pathlib.Path("themes/github/manifest.json")
manifest = json.loads(m.read_text())
manifest["id"] = "io.lawrence.theme.rust-github"
manifest["name"] = "Rust Github Theme"
manifest["version"] = "0.2.0"
manifest["description"] = "GitHub theme with rich Rust highlighting and italics"
m.write_text(json.dumps(manifest, indent=4))
print("patched")