# Runs when a player chooses a team (function tag #steamon:team_chosen).
# Sets the RCT (Steamon Trainers) series to match the chosen team.
# Wooloo has no series of its own and is excluded (it follows one of
# the three series without granting steamon:team/wooloo through this flow).
execute if entity @s[tag=steamon.team.spark] run rctmod player set series steamos_spark @s
execute if entity @s[tag=steamon.team.relic] run rctmod player set series steamos_relic @s
execute if entity @s[tag=steamon.team.might] run rctmod player set series steamos_might @s
