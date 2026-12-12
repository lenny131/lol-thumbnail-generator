# League of Legends Thumbnail Generator
# Copyright (C) 2026  Leonard Cohen
# https://github.com/lenny131/lol-thumbnail-generator
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
########################################################################

# Standard Library Imports

from dataclasses import dataclass

# Local Project Imports

from lol_thumbnail_generator.models.id_value import IdValue

@dataclass
class ParticipantResults:
    ''' Stores participant (player) results. '''
    game_name:str
    tagline:str
    champion: IdValue
    team: str
    role: str
    kills: int
    deaths: int
    assists: int
    item1: IdValue
    item2: IdValue
    item3: IdValue
    item4: IdValue
    item5: IdValue
    item6: IdValue
    trinket: IdValue
    role_bound_item: IdValue
    cs_per_min: float
    summoner_spell1: IdValue
    summoner_spell2: IdValue
    primary_path: IdValue
    keystone: IdValue
    primary_rune1: IdValue
    primary_rune2: IdValue
    primary_rune3: IdValue
    secondary_path: IdValue
    secondary_rune1: IdValue
    secondary_rune2: IdValue
    shard1: IdValue
    shard2: IdValue
    shard3: IdValue