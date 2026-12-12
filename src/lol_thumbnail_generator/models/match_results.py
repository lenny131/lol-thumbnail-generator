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

from lol_thumbnail_generator.models.participant_results import ParticipantResults
from lol_thumbnail_generator.models.team_results import TeamResults

@dataclass
class MatchResults:
    ''' Stores match results. '''
    match_id: str
    version_number: str
    blue_team: TeamResults
    red_team: TeamResults
    player: ParticipantResults