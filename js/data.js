/* Edit this file to update the site. Everything marked `placeholder` is not real business data yet. */
window.YA = {
  contact: {
    // Digits only with country code, e.g. '212600000000'. While empty, WhatsApp opens and lets the visitor pick a chat.
    whatsapp: '',
    whatsappLabel: '+000 000 000 000',
    email: 'hello@example.com',
    address: 'Street, city, country',
    instagram: 'https://www.instagram.com/ya.scooter/'
  },

  // `seen` = features visible on the product photo. `specs` = placeholder figures to replace.
  scooters: [
    {
      id: 'blanc', name: 'YA Blanc', type: 'Electric scooter', w: 2050, h: 2007,
      ground: 'lime', from: 'right',
      line: 'White frame, black stem. The one people ask you about at the lights.',
      long: 'YA Blanc keeps a long, low deck between two full-coverage fenders. The stem folds at the base, so it goes from street to hallway in one movement.',
      seen: ['Folding stem', 'Rear disc brake', 'Kickstand', 'Textured deck'],
      specs: [['Top speed', '25 km/h'], ['Range', '30 km'], ['Weight', '12.5 kg'], ['Max load', '100 kg']],
      detail: { src: 'assets/macro-disc.webp', alt: 'Rear wheel of YA Blanc with its disc brake' }
    },
    {
      id: 'noir', name: 'YA Noir', type: 'Electric scooter', w: 1342, h: 1982,
      ground: 'off', from: 'right',
      line: 'Matte black from bar to fender, with a headlight up front.',
      long: 'YA Noir is the quiet one. A matte frame, a light grey deck and a handlebar display that sits right where you look.',
      seen: ['Front headlight', 'Handlebar display', 'Rear disc brake', 'Kickstand'],
      specs: [['Top speed', '25 km/h'], ['Range', '35 km'], ['Weight', '13.8 kg'], ['Max load', '120 kg']],
      detail: { src: 'assets/macro-wheel.webp', alt: 'Front wheel and headlight of YA Noir' }
    },
    {
      id: 'kick', name: 'YA Kick', type: 'Kick scooter', w: 1526, h: 2085,
      ground: 'grey', from: 'left',
      line: 'No battery and no charger. Push off and go.',
      long: 'YA Kick runs on your own legs. Large open wheels, a sprung front end and a two-stage stem you set to your height.',
      seen: ['Front suspension', 'Height-adjustable stem', 'Rear fender', 'Large front wheel'],
      specs: [['Bar height', '85 to 105 cm'], ['Weight', '5.4 kg'], ['Max load', '100 kg'], ['Front wheel', '200 mm']],
      detail: { src: 'assets/macro-fork.webp', alt: 'Front suspension and wheel of YA Kick' }
    }
  ],

  // x, y = point of the photo to centre (0 to 1), z = zoom
  reasons: [
    { id: 'design', title: 'Modern design', text: 'One straight line from handlebar to deck, a matte finish and very little you could take away.', x: .5, y: .5, z: 1 },
    { id: 'smart', title: 'Smart mobility', text: 'The display sits in the middle of the bar, in your line of sight. Glance down, then eyes back on the road.', x: .42, y: .06, z: 2.5 },
    { id: 'comfort', title: 'Everyday comfort', text: 'A long, textured deck with room for both feet, so you can shift your stance when the ride runs long.', x: .56, y: .78, z: 1.9 },
    { id: 'performance', title: 'Performance', text: 'A disc brake on the rear wheel and a headlight above the front one. Going is only half of it.', x: .76, y: .74, z: 2.7 }
  ],

  gallery: [
    { src: 'slit', w: 1700, h: 1062, alt: 'YA Kick standing in a slanted beam of light on dark paving', cap: 'YA Kick, first light', scooter: 'kick' },
    { src: 'macro-wheel', w: 820, h: 1000, alt: 'Close view of the front wheel and headlight of YA Noir on lime', cap: 'YA Noir, front wheel', scooter: 'noir', one: 1 },
    { src: 'plinth', w: 1105, h: 1445, alt: 'YA Kick on a white block in front of a lime wall', cap: 'YA Kick, in the studio', scooter: 'kick' },
    { src: 'macro-bars', w: 1209, h: 900, alt: 'Handlebar and display of YA Noir', cap: 'YA Noir, handlebar', scooter: 'noir', one: 1 },
    { src: 'studio', w: 1275, h: 1275, alt: 'YA Blanc side on in an all-lime studio with a leaning black block', cap: 'YA Blanc, in the studio', scooter: 'blanc' },
    { src: 'macro-fork', w: 752, h: 1100, alt: 'Front suspension of YA Kick against dark grey', cap: 'YA Kick, front suspension', scooter: 'kick', one: 1 },
    { src: 'macro-disc', w: 670, h: 800, alt: 'Rear disc brake of YA Blanc on lime', cap: 'YA Blanc, rear brake', scooter: 'blanc', one: 1 }
  ]
};
