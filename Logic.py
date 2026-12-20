from rule_builder.options import OptionFilter
from rule_builder.rules import Has, HasAll, HasAny
from .data import Items
from .Rac2Options import ExtendWeaponProgression, RandomizeMegacorpVendor, GlitchLogicDifficulty

# Glitch logic constants
GLITCH_LOGIC_BEGINNER = 0
GLITCH_LOGIC_MEDIUM = 1
GLITCH_LOGIC_HARD = 2
GLITCH_LOGIC_EXPERT = 3

# Filters
glitch_logic_ge_medium = OptionFilter(GlitchLogicDifficulty,GlitchLogicDifficulty.option_medium, "ge")
glitch_logic_ge_hard = OptionFilter(GlitchLogicDifficulty,GlitchLogicDifficulty.option_hard, "ge")
glitch_logic_ge_expert = OptionFilter(GlitchLogicDifficulty,GlitchLogicDifficulty.option_expert, "ge")
can_spiderbot_filter = OptionFilter(RandomizeMegacorpVendor, RandomizeMegacorpVendor.option_false)

# General rules
can_dynamo = Has(Items.DYNAMO.name)
can_tractor = Has(Items.TRACTOR_BEAM.name)
can_swingshot = Has(Items.SWINGSHOT.name)
can_thermanate = Has(Items.THERMANATOR.name)
can_improved_jump = HasAny(Items.HELI_PACK.name, Items.THRUSTER_PACK.name)
can_heli = HasAny(Items.HELI_PACK.name)
can_thruster = Has(Items.THRUSTER_PACK.name)
can_pack_switch = can_heli & can_thruster
can_grind = Has(Items.GRIND_BOOTS.name)
can_gravity = Has(Items.GRAVITY_BOOTS.name)
can_charge = Has(Items.CHARGE_BOOTS.name)
can_hypnotize = Has(Items.HYPNOMATIC.name)
can_glide = Has(Items.GLIDER.name)
can_levitate = Has(Items.LEVITATOR.name)
can_electrolyze = Has(Items.ELECTROLYZER.name)
can_infiltrate = Has(Items.INFILTRATOR.name)
can_lancer = Has(Items.LANCER.name)
can_gravity_bomb = Has(Items.GRAVITY_BOMB.name)
can_spiderbot = (Has(Items.JOBA_COORDS.name) & can_spiderbot_filter) | Has(Items.SPIDERBOT_GLOVE.name)
can_clip = HasAny(Items.DECOY_GLOVE.name, Items.MEGA_DECOY_GLOVE.name, Items.MINITURRET_GLOVE.name,
                  Items.MEGATURRET_GLOVE.name, Items.MEGA_MEGATURRET_GLOVE.name, Items.ULTRA_MEGATURRET_GLOVE.name)
can_long_range_attack = HasAny(Items.LANCER.name, Items.PULSE_RIFLE.name)
can_box_break = Has(Items.BOX_BREAKER.name)
can_sheepinate = Has(Items.SHEEPINATOR.name)
can_rac_1_weapons = HasAny(Items.BOMB_GLOVE.name, Items.TESLA_CLAW.name, Items.VISIBOMB_GUN.name, Items.WALLOPER.name)
can_reach_good_exp_planets = HasAny(Items.YEEDIL_COORDS.name, Items.TABORA_COORDS.name, Items.GRELBIN_COORDS.name, Items.DOBBO_COORDS.name, Items.DAMOSEL_COORDS.name, Items.JOBA_COORDS.name)
can_reach_ship_level = HasAny(Items.FELTZIN_SYSTEM_COORDS.name, Items.HRUGIS_CLOUD_COORDS.name, Items.GORN_COORDS.name)
has_qwark_statuette = Has(Items.QWARK_STATUETTE.name)
has_hypnomatic_parts = Has(Items.HYPNOMATIC_PART.name, 3)
has_every_weapon = HasAll(*(weapon.name for weapon in Items.LV1_WEAPONS))
has_every_nanotech_upgrade = Has(Items.NANOTECH_BOOST.name, count=Items.NANOTECH_BOOST.max_capacity)

# Global locations
skillpoint_nano_to_the_max_rule = has_every_nanotech_upgrade & can_reach_good_exp_planets
skillpoint_weapon_envy_rule = can_reach_good_exp_planets & has_every_weapon
skillpoint_nice_ride_rule = can_reach_ship_level

# Oozla
oozla_end_store_cutscene_rule = can_dynamo | glitch_logic_ge_hard
oozla_tractor_puzzle_pb_rule = can_tractor | glitch_logic_ge_medium
oozla_swamp_ruins_pb_rule = can_dynamo | glitch_logic_ge_hard
oozla_swamp_monster_ii_rule = (can_dynamo & can_gravity) | (can_gravity & glitch_logic_ge_medium)
oozla_skillpoint_prehistoric_rampage_rule = can_long_range_attack
oozla_skillpoint_smash_and_grab_rule = (can_dynamo | glitch_logic_ge_hard) & can_box_break

# Maktar
maktar_photo_booth_rule = can_electrolyze | (glitch_logic_ge_hard & (can_charge | can_pack_switch))
maktar_deactivate_jamming_array_rule = can_tractor | (can_charge & glitch_logic_ge_hard)
maktar_jamming_array_pb_rule = can_tractor | (can_charge & glitch_logic_ge_hard)
maktar_arena_lancer_challenge_rule = can_lancer
maktar_arena_nuke_challenge_rule = can_gravity_bomb
maktar_skillpoint_vandalize_rule = (can_tractor | (can_charge & glitch_logic_ge_hard)) & can_box_break

# Endako
endako_rescue_clank_rule = can_electrolyze
endako_crane_pb_rule = can_electrolyze
endako_crane_nt_rule = (can_electrolyze & can_infiltrate) | (can_clip & glitch_logic_ge_hard)
endako_skillpoint_destroy_all_breakables_rule = ((can_electrolyze & can_infiltrate) | (can_clip & glitch_logic_ge_hard)) & can_box_break
endako_skillpoint_operate_heavy_machinary_rule = can_electrolyze

# Barlow
barlow_inventor_rule = can_swingshot
barlow_hoverbike_race_rule = (can_improved_jump & can_electrolyze) | (can_electrolyze & glitch_logic_ge_hard)
barlow_hound_cave_pb_rule = can_swingshot
barlow_skillpoint_speed_demon_rule = (can_improved_jump & can_electrolyze) | (can_electrolyze & glitch_logic_ge_hard)

# Notak
notak_top_pier_telescreen_rule = (can_improved_jump & can_thermanate) | (can_thermanate & glitch_logic_ge_medium)
notak_worker_bots_rule = (can_heli & can_thermanate) | (can_clip & can_thermanate & glitch_logic_ge_hard)
notak_timed_dynamo_rule = (
        (can_thermanate & can_improved_jump & can_dynamo)
        | (can_thermanate & can_clip & glitch_logic_ge_hard)
        | (can_thermanate & can_dynamo & glitch_logic_ge_medium))

# Siberius
siberius_defeat_thief_rule = can_swingshot
siberius_flamebot_ledge_pb_rule = (
        (can_tractor & can_improved_jump)
        | (glitch_logic_ge_medium & (can_improved_jump | can_tractor)))
siberius_fenced_area_pb_rule = can_heli | (glitch_logic_ge_hard & (can_clip| can_charge))

# Tabora
tabora_meet_angela_rule = (
        (can_heli & can_swingshot) | (can_swingshot & glitch_logic_ge_expert)
        | (can_charge & glitch_logic_ge_medium))
tabora_underground_mines_end_rule = (
        (can_heli & can_swingshot & can_thermanate)
        | (can_swingshot & can_thermanate & glitch_logic_ge_expert)
        | (glitch_logic_ge_medium
           & ((can_charge & can_thermanate) | (can_charge & can_heli) | (can_swingshot & can_heli))))
tabora_underground_mines_pb_rule = (
        (can_heli & can_swingshot & can_thermanate)
        | (can_swingshot & can_thermanate & glitch_logic_ge_expert)
        | (glitch_logic_ge_medium & ((can_heli & can_swingshot) | (can_charge & can_thermanate))))
tabora_canyon_glide_pb_rule = (
        (can_heli & can_swingshot & can_thermanate & can_glide)
        | (can_swingshot & can_thermanate & can_glide & glitch_logic_ge_expert)
        | (glitch_logic_ge_medium
           & ((can_charge & can_thermanate & can_glide) | (can_charge & can_heli & can_glide)
              | (can_swingshot & can_heli & can_glide))))
tabora_northeast_desert_pb_rule = tabora_meet_angela_rule
tabora_canyon_glide_pillar_nt_rule = tabora_canyon_glide_pb_rule | (tabora_meet_angela_rule & glitch_logic_ge_medium)
tabora_skillpoint_heal_your_chi_rule = (
        (can_heli & can_swingshot) | (can_swingshot & glitch_logic_ge_expert)
        | (can_charge & glitch_logic_ge_medium))

# Dobbo
dobbo_defeat_thug_leader_rule = (
        (can_swingshot & can_improved_jump & can_dynamo)
        | (glitch_logic_ge_hard & can_swingshot & (can_charge | can_pack_switch)))
dobbo_facility_terminal_rule = can_swingshot & can_glide & can_dynamo & can_electrolyze
dobbo_spiderbot_room_pb_rule = (
        (can_dynamo & can_swingshot & can_spiderbot)
        | (glitch_logic_ge_hard & (can_spiderbot | can_clip) & ((can_swingshot & can_dynamo)
                                                                 | (can_swingshot & can_charge) | can_pack_switch)))
dobbo_facility_glide_pb_rule = can_swingshot & can_glide & can_dynamo
dobbo_facility_glide_nt_rule = can_swingshot & can_glide & can_dynamo
dobbo_skillpoint_old_skool_rule = can_swingshot & can_improved_jump & can_glide & can_dynamo & can_electrolyze & can_rac_1_weapons
dobbo_skillpoint_dukes_up_rule = (
        (can_swingshot & can_improved_jump & can_dynamo)
        | (glitch_logic_ge_hard & can_swingshot & (can_charge | can_pack_switch)))
dobbo_skillpoint_robo_rampage_rule = (
        (can_swingshot & can_improved_jump & can_dynamo)
        | (glitch_logic_ge_hard & can_swingshot & (can_charge | can_pack_switch)))


# Joba
joba_hoverbike_race_rule = can_swingshot | (can_charge & glitch_logic_ge_hard)
joba_shady_salesman_rule = (can_dynamo & can_improved_jump) | (can_dynamo & glitch_logic_ge_medium)
joba_arena_battle_rule = (
        (can_dynamo & can_improved_jump & can_levitate)
        | (can_dynamo & can_levitate & glitch_logic_ge_medium))
joba_hidden_cliff_pb_rule = (can_dynamo & can_swingshot) | (can_dynamo & can_charge & glitch_logic_ge_hard)
joba_levitator_tower_pb_rule = (
        (can_dynamo & can_improved_jump & can_levitate)
        | (can_dynamo & can_levitate & glitch_logic_ge_medium))
joba_timed_dynamo_nt_rule = can_dynamo
joba_arena_timed_lancer_60_rule = joba_arena_battle_rule & can_lancer
joba_skillpoint_how_fast_was_that_rule = (
        (can_dynamo & can_improved_jump & can_levitate)
        | (can_dynamo & can_levitate & glitch_logic_ge_medium))
joba_skillpoint_thats_impossible_rule = (
        (can_dynamo & can_improved_jump & can_levitate)
        | (can_dynamo & can_levitate & glitch_logic_ge_medium))
joba_skillpoint_bye_bye_birdies_rule = (
        (can_dynamo & can_improved_jump & can_levitate)
        | (can_dynamo & can_levitate & glitch_logic_ge_medium))
joba_skillpoint_wrench_ninja_2_massacre_rule = (
        (can_dynamo & can_improved_jump & can_levitate)
        | (can_dynamo & can_levitate & glitch_logic_ge_medium))

# Todano
todano_search_rocket_silo_rule = (
        (can_electrolyze & can_infiltrate & can_improved_jump)
        | (can_electrolyze & can_clip & glitch_logic_ge_hard)
        | (can_electrolyze & can_infiltrate & glitch_logic_ge_medium))
todano_stuart_zurgo_trade_rule = can_electrolyze & can_tractor & has_qwark_statuette
todano_facility_interior_rule = can_electrolyze & can_tractor
todano_near_stuart_zurgo_pb_rule = can_electrolyze & can_tractor
todano_spiderbot_conveyor_pb_rule = (
        (can_electrolyze & can_tractor & can_improved_jump & can_spiderbot)
        | (can_electrolyze & can_clip & glitch_logic_ge_expert)
        | (can_electrolyze & can_tractor & can_spiderbot & glitch_logic_ge_hard))
todano_rocket_silo_nt_rule = can_electrolyze & can_infiltrate
todano_skillpoint_try_to_sleep_rule = can_sheepinate

# Boldan
boldan_find_fizzwidget_rule = (
        (can_levitate & can_swingshot & can_gravity)
        | (can_swingshot & can_gravity & glitch_logic_ge_hard)
        | (can_swingshot & can_gravity & can_heli & glitch_logic_ge_medium))
boldan_spiderbot_alley_pb_rule = (can_levitate & can_spiderbot) | (can_heli & glitch_logic_ge_medium)
boldan_floating_platform_rule = (
        (can_levitate & can_gravity)
        | (can_gravity & glitch_logic_ge_hard)
        | (can_heli & can_gravity & glitch_logic_ge_medium))
boldan_fountain_nt_rule = can_levitate | glitch_logic_ge_hard | (can_heli & glitch_logic_ge_medium)
boldan_skillpoint_no_shocking_developments_rule = (can_levitate | glitch_logic_ge_hard | (can_heli & glitch_logic_ge_medium)) & can_grind

# Aranos
aranos_control_room_rule = can_gravity & can_infiltrate & can_levitate
aranos_plumber_rule = can_gravity & can_levitate
aranos_under_ship_pb_rule = can_gravity & can_heli
aranos_omniwrench_12000_rule = can_gravity

# Snivelak
snivelak_rescue_angela_rule = can_swingshot & can_grind & can_gravity & can_dynamo
snivelak_dynamo_pb_rule = (
        (can_swingshot & can_grind & can_gravity & can_dynamo & can_heli)
        | (can_swingshot & can_grind & can_gravity & can_dynamo & can_charge & glitch_logic_ge_medium))
snivelak_swingshot_tower_nt_rule = can_swingshot & can_heli
snivelak_skillpoint_moving_violation_rule = can_long_range_attack

# Smolg
smolg_balloon_transmission_rule = (
        (can_improved_jump & can_dynamo & can_electrolyze)
        | (can_dynamo & can_electrolyze & glitch_logic_ge_medium))
smolg_distribution_facility_end_rule = (
        (can_improved_jump & can_dynamo & can_electrolyze & can_grind & can_infiltrate)
        | (can_dynamo & can_electrolyze & can_infiltrate & glitch_logic_ge_hard)
        | (can_dynamo & can_electrolyze & can_grind & can_infiltrate &glitch_logic_ge_medium))
smolg_mutant_crab_rule = (can_swingshot & can_levitate) | (can_levitate & can_charge & glitch_logic_ge_hard)
smolg_floating_platform_pb_rule = smolg_mutant_crab_rule
smolg_warehouse_pb_rule = (can_dynamo & can_improved_jump) | (can_dynamo & glitch_logic_ge_medium)

# Damosel
damosel_hypnotist_rule = (
        (can_swingshot & can_improved_jump & can_thermanate & has_hypnomatic_parts)
        | (has_hypnomatic_parts & glitch_logic_ge_hard & (can_charge | (can_swingshot & can_thermanate))))
damosel_train_rails_rule = can_grind
damosel_frozen_mountain_pb_rule = (
        (can_swingshot & can_improved_jump & can_thermanate & can_grind)
        | (can_charge & glitch_logic_ge_hard)
        | (can_swingshot & can_thermanate & glitch_logic_ge_medium))
damosel_pyramid_pb_rule = (
        (can_swingshot & can_improved_jump & can_hypnotize)
        | (can_hypnotize & glitch_logic_ge_hard & (can_charge | can_swingshot))
        | (can_swingshot & can_hypnotize & glitch_logic_ge_medium))
damosel_skillpoint_safety_deposit_rule =  (can_swingshot & can_improved_jump & can_thermanate) | (glitch_logic_ge_hard & (can_charge | (can_swingshot & can_thermanate)))
damosel_skillpoint_midtown_insanity_rule = can_grind

# Grelbin
grelbin_find_angela_rule = can_hypnotize | (can_heli & glitch_logic_ge_medium)
grelbin_mystic_more_moonstones_rule = (can_glide & can_infiltrate) | (can_heli & glitch_logic_ge_medium)
grelbin_ice_plains_pb_rule = grelbin_mystic_more_moonstones_rule
grelbin_underwater_tunnel_pb_rule = can_hypnotize | (can_heli & glitch_logic_ge_medium)
grelbin_yeti_cave_pb_rule = can_glide & can_infiltrate & can_hypnotize
grelbin_skillpoint_be_a_moon_child_rule = grelbin_mystic_more_moonstones_rule

# Yeedil
yeedil_bridge_grindrail_pb_rule = can_grind
yeedil_defeat_mutated_protopet_rule = (
        (can_hypnotize & can_swingshot & can_infiltrate & can_dynamo & can_improved_jump & can_electrolyze)
        | (can_charge & Has(Items.HOVERBOMB_GUN.name) & can_clip & can_electrolyze & glitch_logic_ge_expert)
        | (can_hypnotize & can_swingshot & can_clip & can_dynamo & can_electrolyze & glitch_logic_ge_hard)
        | (can_hypnotize & can_swingshot & can_infiltrate & can_dynamo & can_electrolyze & glitch_logic_ge_medium))
yeedil_tractor_pillar_pb_rule = (
        (can_hypnotize & can_swingshot & can_infiltrate & can_dynamo & can_improved_jump & can_electrolyze
         & can_tractor & can_grind)
        | (can_charge & Has(Items.HOVERBOMB_GUN.name) & can_clip & can_electrolyze & can_tractor
           & can_grind & glitch_logic_ge_expert)
        | (can_hypnotize & can_swingshot & can_clip & can_dynamo & can_electrolyze & can_tractor
           & can_grind & glitch_logic_ge_hard)
        | (can_hypnotize & can_swingshot & can_infiltrate & can_dynamo & can_electrolyze & can_tractor
           & can_grind & glitch_logic_ge_medium))