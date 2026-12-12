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

# Local Project Imports

from lol_thumbnail_generator.models.match_results import MatchResults
from lol_thumbnail_generator.services.match_data_importer.match_results_json_parser import MatchResultsJsonParser

class FileMatchDataImporter:
    ''' Provides match import functionality from file for testing purposes. '''
    
    def __init__(self, file_path: str, player_name: str, player_tagline: str):
        ''' Initializes a new FileMatchDataImporter object. 
        
        Args:
            file_path: Path to sample file.
            player_name: Player name.
            player_tagline: Player tagline.
        '''

        self._file_path = file_path
        self.player_name = player_name
        self.player_tagline = player_tagline
    
    def get_results(self) -> MatchResults:
        ''' Get match results from file. 
        
        Returns:
            MatchResults object
        '''

        with open(self._file_path) as file: data = json.load(file)
        parser = MatchResultsJsonParser(data, self.player_name, self.player_tagline)
        match_results = parser.get_match_results()
        return match_results