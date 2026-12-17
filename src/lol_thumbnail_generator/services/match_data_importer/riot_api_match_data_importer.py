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

import json
import requests

# Local Project Imports

from lol_thumbnail_generator.models.match_results import MatchResults
from lol_thumbnail_generator.services.match_data_importer.match_results_json_parser import MatchResultsJsonParser

class RiotApiMatchDataImporter:
    ''' Provides match import functionality from Riot API. '''
    
    def __init__(self, base_url: str, api_key: str, match_id: str, player_name: str, player_tagline: str):
        ''' Initializes a new FileMatchDataImporter object. 
        
        Args:
            base_url: Base URL for Riot API.
            api_key: API key generated on developer website. Required to access API.
            match_id: Match Id including region prefix.
            player_name: Player name.
            player_tagline: Player tagline.
        '''

        self.base_url = base_url.rstrip("/\\")
        self.api_key = api_key
        self.match_id = match_id
        self.player_name = player_name
        self.player_tagline = player_tagline
    
    def get_results(self) -> MatchResults:
        ''' Get match results from Riot API. 
        
        Returns:
            MatchResults object
        '''
        response = requests.get(f"{self.base_url}/lol/match/v5/matches/{self.match_id}?api_key={self.api_key}")
        response.raise_for_status()
        data = json.loads(response.content)
        parser = MatchResultsJsonParser(data, self.player_name, self.player_tagline)
        match_results = parser.get_match_results()
        return match_results