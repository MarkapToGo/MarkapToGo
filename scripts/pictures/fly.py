"""Puts the drawn card into an SVG and lets the language icons (from devicon.dev, MIT) fly around the greeting."""
import base64, pathlib, re, sys

card, height = pathlib.Path(sys.argv[1]).read_bytes(), sys.argv[2]
icons = pathlib.Path(__file__).parent / "languages"
order = ("java react swift nodejs python csharp html5 vuejs kotlin cplusplus godot "
         "typescript rust tailwindcss gradle css3 dotnetcore bash javascript mysql objectivec c").split()
light = {"rust", "bash", "objectivec", "gradle", "mysql"}  # dark icons, drawn light on the dark card
sizes = [62, 54, 58, 50]
left, right, top, bottom, round_trip = 82, 1218, 66, 294, 90
r = (bottom - top) / 2
track = f"M{left + r} {top}H{right - r}A{r} {r} 0 0 1 {right - r} {bottom}H{left + r}A{r} {r} 0 0 1 {left + r} {top}Z"
data = lambda kind, content: f"data:image/{kind};base64,{base64.b64encode(content).decode()}"

print(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1300 {height}" width="1300" height="{height}">')
print(f'<image width="1300" height="{height}" href="{data("png", card)}"/>')
for i, name in enumerate(order):
    svg = (icons / f"{name}.svg").read_text()
    if name in light:
        svg = re.sub(r"#[0-9a-fA-F]{3,6}\b", "#f3f4f6", svg).replace("<svg ", '<svg fill="#f3f4f6" ', 1)
    if name == "dotnetcore":  # its letters are holes: put white behind them
        svg = re.sub(r"(<svg[^>]*>)", r'\1<circle cx="64" cy="64" r="56" fill="#fff"/>', svg, count=1)
    size, start = sizes[i % 4], -round_trip * i / len(order)
    bob, tilt = 5 + i % 3, 5 + i % 4
    print(f'''<g><animateMotion dur="{round_trip}s" begin="{start:g}s" repeatCount="indefinite" path="{track}"/>
<g><animateTransform attributeName="transform" type="translate" values="0 -{bob};0 {bob};0 -{bob}" dur="{4 + i % 3}s" begin="-{i * .7:.1f}s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1" keyTimes="0;.5;1"/>
<g><animateTransform attributeName="transform" type="rotate" values="-{tilt};{tilt};-{tilt}" dur="{6 + i % 4}s" begin="-{i * .9:.1f}s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1" keyTimes="0;.5;1"/>
<image x="{-size / 2:g}" y="{-size / 2:g}" width="{size}" height="{size}" href="{data("svg+xml", svg.encode())}"/></g></g></g>''')
print("</svg>")
