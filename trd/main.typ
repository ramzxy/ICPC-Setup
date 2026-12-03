#import "team.typ": *
#let accent = rgb("#365d73")
#let wash = rgb("#edf2f5")
#set page(paper: "a4", flipped: true,
  margin: (x: 8mm, top: 9mm, bottom: 11mm))
#set text(font: "Segoe UI", size: 9pt)
#set par(leading: 0.35em, spacing: 4pt)
#set heading(numbering: none)
#set raw(theme: auto)
#show strong: set text(fill: accent)
#show heading: set text(size: 11pt, fill: accent)
#show heading: set block(width: 100%, fill: wash, inset: (x: 5pt, y: 4pt),
  radius: 2pt, above: 9pt, below: 5pt, sticky: true)
#show raw: set text(font: "JetBrainsMonoNL NFM", size: 7.5pt)
#show raw.where(block: true): set block(width: 100%, fill: luma(97%),
  inset: (x: 4pt, y: 5pt), radius: 2pt,
  above: 5pt, below: 8pt)

#align(center + horizon)[
  #text(11pt, tracking: 1pt, fill: accent)[#upper(institution)]
  #v(8mm)
  #text(28pt, weight: "bold")[#team]
  #v(8mm)
  #text(12pt, fill: accent)[#competition #season]
  #v(2mm)
  #title
]
#pagebreak()
#set page(columns: 4, footer: block(width: 100%,
  stroke: (top: 0.4pt + luma(75%)), inset: (top: 4pt))[
  #text(7pt, fill: luma(35%))[
    #team #h(1fr) #competition #season #h(1fr)
    #context counter(page).display("1")
  ]
])
#set columns(gutter: 5mm)
#counter(page).update(1)
#let title-text(body) = {
  if body.has("text") { body.text }
  else if body.has("children") { body.children.map(title-text).join() }
  else if body.has("body") { title-text(body.body) }
  else { "" }
}
#outline(title: [Chapters], target: heading.where(level: 1), indent: 0pt)
#[
  #show outline: it => context {
    heading(outlined: false, it.title)
    for entry in query(it.target).sorted(key: h => lower(title-text(h.body))) {
      outline.entry(1, entry)
    }
  }
  #outline(title: [Index], target: heading.where(level: 2), indent: 0pt)
]
#pagebreak()
#set page(columns: 3)
#show heading.where(level: 1): set text(fill: white)
#show heading.where(level: 1): set block(fill: accent)
#let entry(body) = layout(size => context {
  let column-height = page.height - page.margin.top - page.margin.bottom
  block(breakable: measure(body, width: size.width).height > column-height, body)
})
#import "library.generated.typ": references
#references(entry)
