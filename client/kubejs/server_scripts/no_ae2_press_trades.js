// Inscriber presses are meant to be found in meteorites: drop any press trade just before a merchant screen opens.
ItemEvents.entityInteracted(event => {
  if (!event.target.getOffers) return
  if (event.target.getOffers().removeIf(offer => /^ae2:.*_press$/.test(String(offer.getResult().id)))) {
    console.info('Removed press trades from a merchant')
  }
})
