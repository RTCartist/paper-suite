from pptx import Presentation

p = Presentation("paper-suite/ppt/examples/live-demos/out/resnet_minimal.pptx")
print("Slides:", len(p.slides))
print(f"Size: {p.slide_width/914400:.2f} x {p.slide_height/914400:.2f} in (16:9)")
s = p.slides[0]
print("Shapes on slide 1:", len(s.shapes))
for sh in s.shapes:
    if sh.has_text_frame:
        text = sh.text_frame.text[:60].replace(chr(10), " / ")
        print(f"  - {text}")
    else:
        print(f"  - shape type {sh.shape_type}")
print()
print("Title textbox style details:")
for sh in s.shapes:
    if sh.has_text_frame and "Deep" in sh.text_frame.text:
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                color = r.font.color.rgb if r.font.color and r.font.color.type else "inherit"
                print(f"  - {r.font.size}pt, color={color}, bold={r.font.bold}, name={r.font.name}")
        break
