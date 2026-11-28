from lol_thumbnail_generator.services.match_data_importer.match_results_json_parser import MatchResultsJsonParser
import json

class FileMatchDataImporter:
    
    def __init__(self, file_path, player_name, player_tagline):
        self._file_path = file_path
        self.player_name = player_name
        self.player_tagline = player_tagline
    
    def get_results(self):
        with open(self._file_path) as file: data = json.load(file)
        parser = MatchResultsJsonParser(data, self.player_name, self.player_tagline)
        match_results = parser.get_match_results()
        return match_results