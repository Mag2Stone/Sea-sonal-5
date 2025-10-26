import json, os

cont_max = 2.0
cont_surface = 1.0
cont_seaside = 0.1
cont_coast = -0.0
cont_shallow = -0.15
cont_ocean = -0.5
cont_deep = -1.1
cont_mushroom = -1.9
cont_min = -2.0

fix_temp = 0.0
temp_max = 2.0
temp_hot = 0.8 + fix_temp
temp_warm = 0.4 + fix_temp
temp_normal = 0.2 + fix_temp
temp_zero = 0 + fix_temp
temp_chilly = -0.1 + fix_temp
temp_cold = -0.3 + fix_temp
temp_freezing = -0.5 + fix_temp
temp_ice = -1.0 + fix_temp
temp_min = -2.0

eros_max = 2
eros_high = 1
eros_zero = 0
eros_low = -1
eros_min = -2

humid_max = 2
humid_high = 1
humid_zero = 0
humid_low = -1
humid_min = -2

weird_max = 2
weird_strange = 1
weird_interesting = 0.5
weird_zero = 0
weird_mundane = -0.5
weird_mundane = -0.5
weird_boring = -1
weird_min = -2

depth_max = 2
depth_cave = 0.8
depth_subsurface = 0.2
depth_zero = 0
depth_surface = -0.6
depth_min = -2

offset_rare = 0.25
offset_normal = 0

# useful regex:
# \s*?\/\/\S*
# //{ "type": "add", "argument1": { "type": "y_clamped_gradient", "from_y": -64, "to_y": 320, "from_value": 2, "to_value": -2 }, "argument2": { "type": "mul", "argument1": 2, "argument2": { "type": "clamp", "min": -0.9, "max": 1, "input": { "type": "add", "argument1": -0.005, "argument2": "minecraft:overworld/continents" } } } }


biome_entries = [
  {
    "biome": "minecraft:warm_ocean",
    "parameters": {
      "continentalness": [ cont_deep, cont_shallow ],
      "temperature": [ temp_warm, temp_hot ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface , depth_subsurface ],
      "offset": 0
    }
  },
  {
    "biome": "minecraft:lukewarm_ocean",
    "parameters": {
      "continentalness": [ cont_deep, cont_shallow ],
      "temperature": [ temp_normal, temp_warm ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface , depth_subsurface ],
      "offset": 0
    }
  },
  {
    "biome": "minecraft:ocean",
    "parameters": {
      "continentalness": [ cont_deep, cont_shallow ],
      "temperature": [ temp_chilly, temp_normal ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface , depth_subsurface ],
      "offset": 0
    }
  },
  {
    "biome": "minecraft:cold_ocean",
    "parameters": {
      "continentalness": [ cont_deep, cont_shallow ],
      "temperature": [ temp_freezing, temp_cold ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface , depth_subsurface ],
      "offset": 0
    }
  },
  {
    "biome": "minecraft:frozen_ocean",
    "parameters": {
      "continentalness": [ cont_deep, cont_shallow ],
      "temperature": [ temp_min, temp_freezing ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ humid_low, humid_high ],
      "depth": [ depth_surface , depth_subsurface ],
      "offset": 0
    }
  },
  {
    "biome": "minecraft:deep_lukewarm_ocean",
    "parameters": {
      "continentalness": [ cont_min, cont_deep ],
      "temperature": [ temp_normal, temp_warm ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": 0
    }
  },
  {
    "biome": "minecraft:deep_ocean",
    "parameters": {
      "continentalness": [ cont_min, cont_deep ],
      "temperature": [ temp_chilly, temp_normal ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": 0
    }
  },
  {
    "biome": "minecraft:deep_cold_ocean",
    "parameters": {
      "continentalness": [ cont_min, cont_deep ],
      "temperature": [ temp_freezing, temp_cold ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": 0
    }
  },
  {
    "biome": "minecraft:deep_frozen_ocean",
    "parameters": {
      "continentalness": [ cont_min, cont_deep ],
      "temperature": [ temp_min, temp_freezing ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": 0
    }
  },
  # {
  #   "biome": "minecraft:river",
  #   "parameters": {
  #     "continentalness": [ cont_surface, cont_max ],
  #     "temperature": [ temp_cold, temp_warm ],
  #     "erosion": [ eros_low, eros_high ],
  #     "humidity": [ humid_low, humid_high ],
  #     "weirdness": [ weird_mundane, weird_interesting ],
  #     "depth": [ depth_surface, depth_subsurface ],
  #     "offset": 0
  #   }
  # },
  # {
  #   "biome": "minecraft:frozen_river",
  #   "parameters": {
  #     "continentalness": [ cont_surface, cont_max ],
  #     "temperature": [ temp_min, temp_cold ],
  #     "erosion": [ eros_low, eros_high ],
  #     "humidity": [ humid_low, humid_high ],
  #     "weirdness": [ weird_mundane, weird_interesting ],
  #     "depth": [ depth_surface, depth_subsurface ],
  #     "offset": 0
  #   }
  # },
  {
    "biome": "minecraft:desert",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface],
      "temperature": [ temp_hot, temp_max ],
      "erosion": [ eros_zero, eros_high ],
      "humidity": [ humid_min, humid_low ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:badlands",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_hot, temp_max ],
      "erosion": [ eros_min, eros_zero ],
      "humidity": [ humid_min, humid_low ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:eroded_badlands",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_hot, temp_max ],
      "erosion": [ eros_zero, eros_high ],
      "humidity": [ humid_min, humid_low ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:wooded_badlands",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_warm, temp_max ],
      "erosion": [ eros_min, eros_zero ],
      "humidity": [ humid_min, humid_zero ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:plains",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_chilly, temp_warm ],
      "erosion": [ eros_high, eros_max ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:sunflower_plains",
    "parameters": {
      "continentalness": [ cont_seaside, cont_surface ],
      "temperature": [ temp_zero, temp_warm ],
      "erosion": [ eros_zero, eros_max ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_interesting , weird_max ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:snowy_plains",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_min, temp_freezing ],
      "erosion": [ eros_zero, eros_max ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:stony_shore",
    "parameters": {
      "continentalness": [ cont_shallow, cont_coast ],
      "temperature": [ temp_freezing, temp_warm ],
      "erosion": [ eros_low, eros_zero ],
      "humidity": [  humid_low , humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:beach",
    "parameters": {
      "continentalness": [ cont_shallow, cont_coast ],
      "temperature": [ temp_chilly , temp_max ],
      "erosion": [ eros_zero , eros_max ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:snowy_beach",
    "parameters": {
      "continentalness": [ cont_shallow, cont_coast ],
      "temperature": [ temp_min, temp_cold ],
      "erosion": [ eros_zero, eros_max ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:snowy_slopes",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_min, temp_freezing ],
      "erosion": [ eros_low, eros_zero],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [ weird_mundane, weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:meadow",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_chilly , temp_warm ],
      "erosion": [ eros_zero , eros_max ],
      "humidity": [ humid_low , humid_high ],
      "weirdness": [  weird_min , weird_boring ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:windswept_hills",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_cold , temp_chilly ],
      "erosion": [ eros_zero , eros_max ],
      "humidity": [ humid_low , humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:windswept_gravelly_hills",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_cold, temp_normal ],
      "erosion": [ eros_zero, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:grove",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_ice, temp_freezing ],
      "erosion": [ eros_low, eros_zero ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_interesting , weird_strange ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:cherry_grove",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_warm, temp_hot ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_zero ],
      "weirdness": [  weird_interesting , weird_strange ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:taiga",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_cold, temp_zero ],
      "erosion": [ eros_low, eros_zero ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  # {
  #   "biome": "terralith:birch_taiga",
  #   "parameters": {
  #     "continentalness": [ cont_coast, cont_surface ],
  #     "temperature": [ temp_cold, temp_normal ],
  #     "erosion": [ eros_low, eros_zero ],
  #     "humidity": [ humid_low, humid_high ],
  #     "weirdness": [  weird_mundane , weird_interesting ],
  #     "depth": [ depth_surface, depth_subsurface ],
  #     "offset": offset_normal
  #   }
  # },
  {
    "biome": "minecraft:snowy_taiga",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_min, temp_cold ],
      "erosion": [ eros_zero, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:old_growth_spruce_taiga",
    "parameters": {
      "continentalness": [ cont_seaside, cont_surface ],
      "temperature": [ temp_cold, temp_normal ],
      "erosion": [ eros_low, eros_zero ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:old_growth_pine_taiga",
    "parameters": {
      "continentalness": [ cont_seaside, cont_surface ],
      "temperature": [ temp_cold, temp_normal ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_min , weird_mundane ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:ice_spikes",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_min, temp_ice ],
      "erosion": [ eros_low, eros_zero ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:jagged_peaks",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_freezing, temp_zero ],
      "erosion": [ eros_min, eros_low ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:stony_peaks",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_normal, temp_hot ],
      "erosion": [ eros_min, eros_low ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_interesting , weird_strange ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:frozen_peaks",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_min, temp_cold ],
      "erosion": [ eros_min, eros_low ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_interesting , weird_strange ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:jungle",
    "parameters": {
      "continentalness": [ cont_coast, cont_max ],
      "temperature": [ temp_warm, temp_hot ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_zero, humid_max ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:bamboo_jungle",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_warm, temp_hot ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_zero, humid_max ],
      "weirdness": [  weird_interesting , weird_max ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:sparse_jungle",
    "parameters": {
      "continentalness": [ cont_coast, cont_max ],
      "temperature": [ temp_warm, temp_hot ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_zero, humid_max ],
      "weirdness": [  weird_min , weird_boring ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:swamp",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_chilly, temp_zero ],
      "erosion": [ eros_zero, eros_high ],
      "humidity": [ humid_zero, humid_max ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:mangrove_swamp",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_zero, temp_warm ],
      "erosion": [ eros_zero, eros_high ],
      "humidity": [ humid_zero, humid_max ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:forest",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_zero, temp_warm ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:windswept_forest",
    "parameters": {
      "continentalness": [ cont_seaside, cont_surface ],
      "temperature": [ temp_cold, temp_normal ],
      "erosion": [ eros_zero, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_boring , weird_mundane ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  # {
  #   "biome": "minecraft:windswept_forest",
  #   "parameters": {
  #     "continentalness": [ cont_coast, cont_surface ],
  #     "temperature": [ temp_cold, temp_normal ],
  #     "erosion": [ eros_zero, eros_high ],
  #     "humidity": [ humid_low, humid_high ],
  #     "weirdness": [  weird_interesting , weird_strange ],
  #     "depth": [ depth_surface, depth_subsurface ],
  #     "offset": offset_normal
  #   }
  # },
  {
    "biome": "minecraft:flower_forest",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_zero, temp_warm ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:birch_forest",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_zero, temp_warm ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:old_growth_birch_forest",
    "parameters": {
      "continentalness": [ cont_seaside, cont_surface ],
      "temperature": [ temp_zero, temp_warm ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_min , weird_mundane ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:dark_forest",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_chilly, temp_normal ],
      "erosion": [ eros_low, eros_zero ],
      "humidity": [ humid_zero, humid_high ],
      "weirdness": [  weird_interesting , weird_max ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:savanna",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_warm, temp_hot ],
      "erosion": [ eros_low, eros_zero ],
      "humidity": [ humid_min, humid_zero ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:savanna_plateau",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_warm, temp_hot ],
      "erosion": [ eros_low, eros_zero ],
      "humidity": [ humid_min, humid_zero ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:windswept_savanna",
    "parameters": {
      "continentalness": [ cont_coast, cont_surface ],
      "temperature": [ temp_warm, temp_hot ],
      "erosion": [ eros_zero, eros_high ],
      "humidity": [ humid_min, humid_zero ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:dripstone_caves",
    "parameters": {
      "continentalness": [ cont_surface, cont_max ],
      "temperature": [ temp_cold, temp_hot ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_subsurface, depth_cave ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:lush_caves",
    "parameters": {
      "continentalness": [ cont_min, cont_max ],
      "temperature": [ temp_cold, temp_hot ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_subsurface, depth_cave ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:deep_dark",
    "parameters": {
      "continentalness": [ cont_min, cont_max ],
      "temperature": [ temp_cold, temp_hot ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [ humid_low, humid_high ],
      "weirdness": [  weird_mundane , weird_interesting ],
      "depth": [ depth_cave, depth_max ],
      "offset": offset_normal
    }
  },
  {
    "biome": "minecraft:mushroom_fields",
    "parameters": {
      "continentalness": [ cont_min, cont_mushroom ],
      "temperature": [ temp_chilly, temp_normal ],
      "erosion": [ eros_low, eros_high ],
      "humidity": [  humid_low , humid_high ],
      "weirdness": [ weird_interesting, weird_strange ],
      "depth": [ depth_surface, depth_subsurface ],
      "offset": offset_rare
    }
  }
]


# Final JSON structure
dimension_data = {
    "type": "minecraft:overworld",
    "generator": {
        "type": "minecraft:noise",
        "biome_source": {
            "type": "minecraft:multi_noise",
            "biomes": biome_entries
        },
        "settings": "minecraft:overworld"
    }
}

# Output path
output_path = 'data/minecraft/dimension/overworld.json'
os.makedirs(os.path.dirname(output_path), exist_ok=True)

# Write to file
with open(output_path, 'w') as f:
    json.dump(dimension_data, f, indent=2)
    print(f"✅ Dimension JSON written to {output_path}")