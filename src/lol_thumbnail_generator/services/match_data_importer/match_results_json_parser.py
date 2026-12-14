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

from typing import Any

# Local Project Imports

from lol_thumbnail_generator.models.asset import Asset
from lol_thumbnail_generator.models.champion import Champion
from lol_thumbnail_generator.models.match_results import MatchResults
from lol_thumbnail_generator.models.participant_results import ParticipantResults
from lol_thumbnail_generator.models.team_results import TeamResults

class MatchResultsJsonParser:
    ''' Used to convert match results JSON into MatchResults object '''

    def __init__(self, data: Any, player_name: str, player_tagline:str):
        ''' Initializes a new MatchResultsJsonParser object. 
        
        Args:
            data: JSON data.
            player_name: Player name.
            player_tagline: Player tagline.
        '''

        self._data = data
        self.player_name = player_name
        self.player_tagline = player_tagline

    def get_match_results(self) -> MatchResults:
        ''' Parse match results JSON data.

        Returns:
            MatchResults object.

        Raises:
            ValueError: Raises error if it encounters an invalid value for team id or team position.
            RuntimeError: Raises error if one of the roles hasn't been filled by any players in the match data.
        '''
        blue_top: ParticipantResults | None = None
        blue_jungle: ParticipantResults | None = None
        blue_mid: ParticipantResults | None = None
        blue_bot: ParticipantResults | None = None
        blue_support: ParticipantResults | None = None
        red_top: ParticipantResults | None = None
        red_jungle: ParticipantResults | None = None
        red_mid: ParticipantResults | None = None
        red_bot: ParticipantResults | None = None
        red_support: ParticipantResults | None = None
        player: ParticipantResults | None = None

        for participant in self._data["info"]["participants"]:
            if (participant["teamId"] != 100 and participant["teamId"] != 200): # 100 = blue, 200 = red
                raise ValueError(f"Invalid team id: {participant["teamId"]}")
            if (participant["teamPosition"] != "TOP" and participant["teamPosition"] != "JUNGLE" and participant["teamPosition"] != "MIDDLE"
                and participant["teamPosition"] != "BOTTOM" and participant["teamPosition"] != "UTILITY"):
                raise ValueError(f"Invalid team position: {participant["teamPosition"]}")
            
            if (participant["teamId"] == 100):
                team = "Blue"
            else:
                team = "Red"

            match participant["teamPosition"]: 
                case "TOP":
                    role = "Top" 
                case "JUNGLE":
                    role = "Jungle"
                case "MIDDLE":
                    role = "Mid"
                case "BOTTOM":
                    role = "Bot"
                case "UTILITY":
                    role = "Utility"
                case _:
                    raise RuntimeError(f"Couldn't parse role: {participant["teamPosition"]}") # This should never happen.

            lane_cs = participant["totalMinionsKilled"]
            jungle_cs = participant["neutralMinionsKilled"]
            total_cs = lane_cs + jungle_cs

            # Calculate CS per minute
            duration_minutes = self._data["info"]["gameDuration"] / 60
            cs_per_min = total_cs / duration_minutes
            
            newParticipant = ParticipantResults(participant["riotIdGameName"], participant["riotIdTagline"], Champion(participant["championId"], "", "", ""),
                                                team, role, participant["kills"], participant["deaths"], participant["assists"],
                                                Asset(participant["item0"], "", ""), Asset(participant["item1"], "", ""), Asset(participant["item2"], "", ""),
                                                Asset(participant["item3"], "", ""), Asset(participant["item4"], "", ""), Asset(participant["item5"], "", ""),
                                                Asset(participant["item6"], "", ""), Asset(participant["roleBoundItem"], "", ""),
                                                cs_per_min, Asset(participant["summoner1Id"], "", ""), Asset(participant["summoner2Id"], "", ""),
                                                Asset(participant["perks"]["styles"][0]["style"], "", ""), Asset(participant["perks"]["styles"][0]["selections"][0]["perk"], "", ""),
                                                Asset(participant["perks"]["styles"][0]["selections"][1]["perk"], "", ""), Asset(participant["perks"]["styles"][0]["selections"][2]["perk"], "", ""),
                                                Asset(participant["perks"]["styles"][0]["selections"][3]["perk"], "", ""), Asset(participant["perks"]["styles"][1]["style"], "", ""),
                                                Asset(participant["perks"]["styles"][1]["selections"][0]["perk"], "", ""), Asset(participant["perks"]["styles"][1]["selections"][1]["perk"], "", ""),
                                                Asset(participant["perks"]["statPerks"]["offense"], "", ""), Asset(participant["perks"]["statPerks"]["flex"], "", ""),
                                                Asset(participant["perks"]["statPerks"]["defense"], "", "")) 

            if (newParticipant.game_name == self.player_name and newParticipant.tagline == self.player_tagline):
                player = newParticipant
            
            match participant["teamPosition"]: # type: ignore
                case "TOP":
                    match participant["teamId"]: # type: ignore
                        case 100:
                            blue_top = newParticipant
                        case 200:
                            red_top = newParticipant
                case "JUNGLE":
                    match participant["teamId"]: # type: ignore
                        case 100:
                            blue_jungle = newParticipant
                        case 200:
                            red_jungle = newParticipant
                case "MIDDLE":
                    match participant["teamId"]: # type: ignore
                        case 100:
                            blue_mid = newParticipant
                        case 200:
                            red_mid = newParticipant
                case "BOTTOM":
                    match participant["teamId"]: # type: ignore
                        case 100:
                            blue_bot = newParticipant
                        case 200:
                            red_bot = newParticipant
                case "UTILITY":
                    match participant["teamId"]: # type: ignore
                        case 100:
                            blue_support = newParticipant
                        case 200:
                            red_support = newParticipant

        if blue_top is None:
            raise RuntimeError("Blue Top player is missing from match results.")
        if blue_jungle is None:
            raise RuntimeError("Blue Jungle player is missing from match results.")
        if blue_mid is None:
            raise RuntimeError("Blue Mid player is missing from match results.")
        if blue_bot is None:
            raise RuntimeError("Blue Bot player is missing from match results.")
        if blue_support is None:
            raise RuntimeError("Blue Support player is missing from match results.")
        if red_top is None:
            raise RuntimeError("Red Top player is missing from match results.")
        if red_jungle is None:
            raise RuntimeError("Red Jungle player is missing from match results.")
        if red_mid is None:
            raise RuntimeError("Red Mid player is missing from match results.")
        if red_bot is None:
            raise RuntimeError("Red Bot player is missing from match results.")
        if red_support is None:
            raise RuntimeError("Red Support player is missing from match results.")    
        if player is None:
            raise RuntimeError("Couldn't find specified player in this match.")              

        blue_team = TeamResults(blue_top, blue_jungle, blue_mid, blue_bot, blue_support)
        red_team = TeamResults(red_top, red_jungle, red_mid, red_bot, red_support)

        return MatchResults(self._data["metadata"]["matchId"], self._data["info"]["gameVersion"], blue_team, red_team, player)