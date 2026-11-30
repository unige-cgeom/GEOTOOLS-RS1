// GEOTOOLS-RS — en-tête et pied de page des documents PDF (TP)
// Le chemin du logo commence par « / » : il est relatif à la racine du projet Quarto.
#set page(
  header: context {
    if counter(page).get().first() == 1 [
      #image("/assets/unige-logo.png", height: 1.0cm)
    ] else [
      #set text(size: 8pt, fill: rgb("#6c757d"))
      GEOTOOLS-RS · Télédétection et traitement d’images (T406034)
      #h(1fr)
      Université de Genève
      #v(-6pt)
      #line(length: 100%, stroke: 0.6pt + rgb("#CF0063"))
    ]
  },
  footer: context [
    #set text(size: 8pt, fill: rgb("#6c757d"))
    #h(1fr)
    #counter(page).display("1 / 1", both: true)
    #h(1fr)
  ],
)
