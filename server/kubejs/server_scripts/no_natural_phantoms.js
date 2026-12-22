// Stops natural phantoms only: /summon and spawn eggs keep working.
ServerEvents.loaded(event => {
  event.server.runCommandSilent('gamerule doInsomnia false')
})
