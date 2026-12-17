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

import os
from pathlib import Path
import sys

# Third-Party Library Imports

from PySide6.QtCore import QObject, Slot, QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

# Local Project Imports

from lol_thumbnail_generator.models.match_results import MatchResults
from lol_thumbnail_generator.services.data_dragon.data_dragon_fetcher import DataDragonFetcher
#from lol_thumbnail_generator.services.match_data_importer.file_match_data_importer import FileMatchDataImporter
from lol_thumbnail_generator.services.match_data_importer.riot_api_match_data_importer import RiotApiMatchDataImporter
from lol_thumbnail_generator.services.thumbnail_generator.thumbnail_generator import ThumbnailGenerator

os.environ["QT_QUICK_CONTROLS_STYLE"] = "Basic"

# Function Definitions

def get_license_notice() -> str:
    ''' Generates the license details of this project for display. '''

    return """League of Legends Thumbnail Generator  Copyright (C) 2026  Leonard Cohen
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions; see the LICENSE file for details.
"""

def get_match_summary(match_results: MatchResults) -> str:
    ''' Generates a text summary of a match. '''

    match_summary = f"""Match ID: {match_results.match_id}
Version Number: {match_results.version_number}
Blue Top: {match_results.blue_team.top.game_name}#{match_results.blue_team.top.tagline}: {match_results.blue_team.top.champion.name}
Blue Jungle: {match_results.blue_team.jungle.game_name}#{match_results.blue_team.jungle.tagline}: {match_results.blue_team.jungle.champion.name}
Blue Mid: {match_results.blue_team.mid.game_name}#{match_results.blue_team.mid.tagline}: {match_results.blue_team.mid.champion.name}
Blue Bot: {match_results.blue_team.bot.game_name}#{match_results.blue_team.bot.tagline}: {match_results.blue_team.bot.champion.name}
Blue Support: {match_results.blue_team.support.game_name}#{match_results.blue_team.support.tagline}: {match_results.blue_team.support.champion.name}
Red Top: {match_results.red_team.top.game_name}#{match_results.red_team.top.tagline}: {match_results.red_team.top.champion.name}
Red Jungle: {match_results.red_team.jungle.game_name}#{match_results.red_team.jungle.tagline}: {match_results.red_team.jungle.champion.name}
Red Mid: {match_results.red_team.mid.game_name}#{match_results.red_team.mid.tagline}: {match_results.red_team.mid.champion.name}
Red Bot: {match_results.red_team.bot.game_name}#{match_results.red_team.bot.tagline}: {match_results.red_team.bot.champion.name}
Red Support: {match_results.red_team.support.game_name}#{match_results.red_team.support.tagline}: {match_results.red_team.support.champion.name}

Results for {match_results.player.game_name}#{match_results.player.tagline}:
Champion: {match_results.player.champion.key}, {match_results.player.champion.name}, {match_results.player.champion.icon_path}
Team: {match_results.player.team}
Role: {match_results.player.role}
KDA: {match_results.player.kills}/{match_results.player.deaths}/{match_results.player.assists}
CS/min: {match_results.player.cs_per_min}
Item 1: {match_results.player.item1.id}, {match_results.player.item1.value}, {match_results.player.item1.icon_path}
Item 2: {match_results.player.item2.id}, {match_results.player.item2.value}, {match_results.player.item2.icon_path}
Item 3: {match_results.player.item3.id}, {match_results.player.item3.value}, {match_results.player.item3.icon_path}
Item 4: {match_results.player.item4.id}, {match_results.player.item4.value}, {match_results.player.item4.icon_path}
Item 5: {match_results.player.item5.id}, {match_results.player.item5.value}, {match_results.player.item5.icon_path}
Item 6: {match_results.player.item6.id}, {match_results.player.item6.value}, {match_results.player.item6.icon_path}
Trinket: {match_results.player.trinket.id}, {match_results.player.trinket.value}, {match_results.player.trinket.icon_path}
Role Bound Item {match_results.player.role_bound_item.id}, {match_results.player.role_bound_item.value}, {match_results.player.role_bound_item.icon_path}
Summoner Spell 1: {match_results.player.summoner_spell1.id}, {match_results.player.summoner_spell1.value}, {match_results.player.summoner_spell1.icon_path}
Summoner Spell 2: {match_results.player.summoner_spell2.id}, {match_results.player.summoner_spell2.value}, {match_results.player.summoner_spell2.icon_path}
Primary Rune Path: {match_results.player.primary_path}
Keystone Rune: {match_results.player.keystone}
Primary Rune 1: {match_results.player.primary_rune1}
Primary Rune 2: {match_results.player.primary_rune2}
Primary Rune 3: {match_results.player.primary_rune3}
Secondary Rune Path: {match_results.player.secondary_path}
Secondary Rune 1: {match_results.player.secondary_rune1}
Secondary Rune 2: {match_results.player.secondary_rune2}
Shard 1: {match_results.player.shard1}
Shard 2: {match_results.player.shard2}
Shard 3: {match_results.player.shard3}"""
    return match_summary

# Backend Class

class Backend(QObject):
    ''' This class contains app logic and can be used by QML frontend. '''

    def __init__(self):
        ''' Initializes instance of Backend. '''

        super().__init__()
        self.match_results = None
        self.ddragon = DataDragonFetcher("https://ddragon.leagueoflegends.com/", f"{Path(__file__).resolve().parent}/ddragon_cache/")
        self.selected_skin = None

    @Slot(result=str)
    def get_license_notice(self) -> str:
        ''' Get the license details of this project for display. '''
        return get_license_notice()
    
    @Slot(str, str, str, str, result=str)
    def get_match_results(self, api_key: str, match_id: str, game_name: str, tagline: str) -> str:
        ''' Get match results.
        
        Retrieves the match results from Riot API for the specified match. Also identifies a specific
        player in the match which will be useful when generating the thumbnail later. 
        Currently imports from a file instead of Riot API.
        The backend object will store match results.

        Args:
            api_key: Developer key required to access Riot API.
            match_id: Id of the requested match. Must include region (ex: NA1_).
            game_name: Player's name.
            tagline: Player's tagline.

        Returns:
            A summary of the match which can be displayed in the app's ui.
            Includes a list of all players and details about the requested player.

        '''

        # Get match results from Riot API (or from sample file for testing purposes).

        #importer = FileMatchDataImporter(f"{Path(__file__).resolve().parent}/assets/sample_data/sample_match_data.json", game_name, tagline)
        importer = RiotApiMatchDataImporter("https://americas.api.riotgames.com", api_key, match_id, game_name, tagline)
        self.match_results = importer.get_results()

        # Set version number for Data Dragon based on which version of League this match was played.

        self.ddragon.set_version(self.match_results.version_number)

        # Get champion details from Data Dragon

        self.match_results.blue_team.top.champion = self.ddragon.get_champion_details(self.match_results.blue_team.top.champion.key)
        self.match_results.blue_team.jungle.champion = self.ddragon.get_champion_details(self.match_results.blue_team.jungle.champion.key)
        self.match_results.blue_team.mid.champion = self.ddragon.get_champion_details(self.match_results.blue_team.mid.champion.key)
        self.match_results.blue_team.bot.champion = self.ddragon.get_champion_details(self.match_results.blue_team.bot.champion.key)
        self.match_results.blue_team.support.champion = self.ddragon.get_champion_details(self.match_results.blue_team.support.champion.key)
        self.match_results.red_team.top.champion = self.ddragon.get_champion_details(self.match_results.red_team.top.champion.key)
        self.match_results.red_team.jungle.champion = self.ddragon.get_champion_details(self.match_results.red_team.jungle.champion.key)
        self.match_results.red_team.mid.champion = self.ddragon.get_champion_details(self.match_results.red_team.mid.champion.key)
        self.match_results.red_team.bot.champion = self.ddragon.get_champion_details(self.match_results.red_team.bot.champion.key)
        self.match_results.red_team.support.champion = self.ddragon.get_champion_details(self.match_results.red_team.support.champion.key)

        self.selected_skin = self.match_results.player.champion.skins["0"]

        # Get item details from Data Dragon.

        self.match_results.player.item1 = self.ddragon.get_item_details(self.match_results.player.item1.id)
        self.match_results.player.item2 = self.ddragon.get_item_details(self.match_results.player.item2.id)
        self.match_results.player.item3 = self.ddragon.get_item_details(self.match_results.player.item3.id)
        self.match_results.player.item4 = self.ddragon.get_item_details(self.match_results.player.item4.id)
        self.match_results.player.item5 = self.ddragon.get_item_details(self.match_results.player.item5.id)
        self.match_results.player.item6 = self.ddragon.get_item_details(self.match_results.player.item6.id)
        self.match_results.player.trinket = self.ddragon.get_item_details(self.match_results.player.trinket.id)
        self.match_results.player.role_bound_item = self.ddragon.get_item_details(self.match_results.player.role_bound_item.id)

        # Get summoner spell details from Data Dragon.

        self.match_results.player.summoner_spell1 = self.ddragon.get_summoner_spell_details(self.match_results.player.summoner_spell1.id)
        self.match_results.player.summoner_spell2 = self.ddragon.get_summoner_spell_details(self.match_results.player.summoner_spell2.id)

        # Get rune details from Data Dragon

        self.match_results.player.primary_path = self.ddragon.get_rune_details(self.match_results.player.primary_path.id)
        self.match_results.player.keystone = self.ddragon.get_rune_details(self.match_results.player.keystone.id)
        self.match_results.player.primary_rune1 = self.ddragon.get_rune_details(self.match_results.player.primary_rune1.id)
        self.match_results.player.primary_rune2 = self.ddragon.get_rune_details(self.match_results.player.primary_rune2.id)
        self.match_results.player.primary_rune3 = self.ddragon.get_rune_details(self.match_results.player.primary_rune3.id)
        self.match_results.player.secondary_path = self.ddragon.get_rune_details(self.match_results.player.secondary_path.id)
        self.match_results.player.secondary_rune1 = self.ddragon.get_rune_details(self.match_results.player.secondary_rune1.id)
        self.match_results.player.secondary_rune2 = self.ddragon.get_rune_details(self.match_results.player.secondary_rune2.id)
        self.match_results.player.shard1 = self.ddragon.get_rune_details(self.match_results.player.shard1.id)
        self.match_results.player.shard2 = self.ddragon.get_rune_details(self.match_results.player.shard2.id)
        self.match_results.player.shard3 = self.ddragon.get_rune_details(self.match_results.player.shard3.id)

        return get_match_summary(self.match_results)

    @Slot(result=list)
    def get_skins(self): # type: ignore
        skins = []
        for skin in self.match_results.player.champion.skins.values(): # type: ignore
            skins.append({"id": skin.id, "text": skin.value}) # type: ignore
        return skins # type: ignore

    @Slot(str)
    def select_skin(self, skin_id: str):
        if self.match_results is not None:
            self.selected_skin = self.match_results.player.champion.skins[skin_id]

    @Slot()
    @Slot(QUrl)
    def generate_image(self, save_path: QUrl | None = None):
        if self.match_results is None:
            raise RuntimeError("Can't generate thumbnail before getting match results.")
        
        if self.selected_skin is None:
            raise RuntimeError("Can't generate thumbnail before selecting skin.")
        
        generator = ThumbnailGenerator(self.ddragon, f"{Path(__file__).resolve().parent}/assets/images/")
        thumbnail = generator.generate_thumbnail(self.match_results, self.selected_skin)

        if save_path is None:
            thumbnail.show()
        else:
            thumbnail.save(save_path.toLocalFile())


# Startup Code

if __name__ == "__main__":
    
    # Print the license to the terminal.

    print(get_license_notice())

    # Open the UI.

    app = QGuiApplication(sys.argv)
    engine = QQmlApplicationEngine()
    backend = Backend()
    engine.rootContext().setContextProperty("backend", backend)
    engine.addImportPath(sys.path[0])
    engine.loadFromModule("ui", "Main")
    if not engine.rootObjects():
        sys.exit(-1)
    exit_code = app.exec()
    del engine
    sys.exit(exit_code)

# player_name = "GoldenDango"
# player_tagline = "49583"


