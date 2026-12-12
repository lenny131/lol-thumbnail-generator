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

#from datetime import datetime
import json
from pathlib import Path
import requests
from typing import Any

class DataDragonFetcher:
    ''' Provides access to Data Dragon. '''
    def __init__(self, base_url: str, cache_path: str):
        ''' Initializes a new DataDragonFetcher object. 
        
        Args:
            base_url: Base URL for Data Dragon on the League of Legends website.
            cache_path: Root folder where Data Dragon files are downloaded to.
        '''
        self._base_url = base_url.rstrip("/\\")
        self._cache_path = cache_path.rstrip("/\\")
        self._version_number = ""
        self._items = None
        self._summoner_spells = None

    def set_version(self, match_version_number: str) -> None:
        ''' Set the version number. This is used to get files from the correct version folder in Data Dragon.

        Args:
            match_version_number: League of Legends version number from match data.
                Data Dragon Fetcher will match this version number to the version number list in Data Dragon.
        '''
        match_version_split = match_version_number.split(".")
        if len(match_version_split) < 2:
            raise ValueError(f"Invalid match version number: {match_version_number}")

        file_path = "api/versions.json"
        self._download_file(file_path)
        versions = self._read_json_file(file_path)

        for version_number in versions:
            version_split = version_number.split(".")
            if len(version_split) > 2 and match_version_split[0] == version_split[0] and match_version_split[1] == version_split[1]:
                self._version_number = version_number
                return

        raise ValueError(f"Can't find match version number in Data Dragon: {match_version_number}")

    def get_item_name(self, item_id: str) -> str:
        ''' Gets the name of an item from the item id

        Args:
            item_id: Item Id
        '''
        if self._version_number == "":
            raise RuntimeError("Version number hasn't been set; can't get items from Data Dragon.")

        if self._items is None:
            file_path = f"cdn/{self._version_number}/data/en_US/item.json"
            self._download_file(file_path)
            item_data = self._read_json_file(file_path)
            self._items = {my_item_id: details["name"] for my_item_id, details in item_data["data"].items()}

        item_name = self._items.get(str(item_id))
        if item_name is None:
            item_name = "Not Found"
        return item_name

    def get_summoner_spell_name(self, summoner_spell_id: str) -> str:
        ''' Gets the name of a summoner spell from the summoner spell id
        
        Args:
            summoner_spell_id: Summoner spell id
        '''
        if self._version_number == "":
            raise RuntimeError("Version number hasn't been set; can't get summoner spells from Data Dragon.")

        if self._summoner_spells is None:
            file_path = f"cdn/{self._version_number}/data/en_US/summoner.json"
            self._download_file(file_path)
            summoner_spell_data = self._read_json_file(file_path)
            self._summoner_spells = {spell["key"]: spell["name"] for spell in summoner_spell_data["data"].values()}

        summoner_spell_name = self._summoner_spells.get(str(summoner_spell_id))
        if summoner_spell_name is None:
            summoner_spell_name = "Not Found"
        return summoner_spell_name

    # Runes URL: https://ddragon.leagueoflegends.com/cdn/16.23.1/data/en_US/runesReforged.json


    def _download_file(self, file_path: str) -> None:
        ''' Check if requested file exists in the cache and downloads it from Data Dragon if necessary.

        Args:
            file_path: Path of file to download.
                This is a relative path from the root folder/URL and is the same in both
                Data Dragon and the cache folder.
        '''
        destination_path = self._get_cache_path(file_path)
        if not destination_path.is_file(): # need to add file create/modified date logic
            response = requests.get(f"{self._base_url}/{file_path}")
            response.raise_for_status()
            destination_path.parent.mkdir(parents=True, exist_ok=True)
            destination_path.write_bytes(response.content)

    def _get_cache_path(self, file_path:str) -> Path:
        return Path(f"{self._cache_path}/{file_path}")

    def _read_json_file(self, file_path: str) -> Any:
        with open(self._get_cache_path(file_path)) as file: data = json.load(file)
        return data