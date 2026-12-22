// ParCool draws its stamina icons even when the HUD is hidden.
const $Minecraft = Java.loadClass('net.minecraft.client.Minecraft')
const $RenderGuiLayer = Java.loadClass('net.neoforged.neoforge.client.event.RenderGuiLayerEvent$Pre')

NativeEvents.onEvent($RenderGuiLayer, event => {
  if ($Minecraft.getInstance().options.hideGui && event.getName().getNamespace() == 'parcool') event.setCanceled(true)
})
