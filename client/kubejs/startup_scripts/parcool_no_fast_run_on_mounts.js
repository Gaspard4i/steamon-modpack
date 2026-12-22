// ParCool plays its fast run animation on a ridden Pokemon when the sprint key is held.
const $TryToStart = Java.loadClass('com.alrex.parcool.api.action.ParCoolActionEvent$TryToStart')
const $TryToContinue = Java.loadClass('com.alrex.parcool.api.action.ParCoolActionEvent$TryToContinue')
const $FastRun = Java.loadClass('com.alrex.parcool.common.action.impl.FastRun')

const stopOnMount = event => {
  if (event.getPlayer().isPassenger() && event.getAction() instanceof $FastRun) event.setCanceled(true)
}

NativeEvents.onEvent($TryToStart, stopOnMount)
NativeEvents.onEvent($TryToContinue, stopOnMount)
