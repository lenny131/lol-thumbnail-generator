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

# Local Project Imports

from lol_thumbnail_generator.models.asset import Asset
from lol_thumbnail_generator.models.champion import Champion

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
        self._champions = None
        self._items = None
        self._summoner_spells = None
        self._runes = None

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
        self.get_file(file_path)
        versions = self._read_json_file(file_path)

        for version_number in versions:
            version_split = version_number.split(".")
            if len(version_split) > 2 and match_version_split[0] == version_split[0] and match_version_split[1] == version_split[1]:
                if self._version_number != version_number:
                    self._champions = None
                    self._items = None
                    self._summoner_spells = None
                    self._runes = None
                self._version_number = version_number
                return

        raise ValueError(f"Can't find match version number in Data Dragon: {match_version_number}")

    def get_champion_details(self, key: str) -> Champion:
        ''' Gets the details of a champion from the champion key
        
        Args:
            key: Champion key

        Raises:
            RuntimeError: Version number hasn't been previously set.
            ValueError: Champion key is not found.
        '''

        if self._version_number == "":
            raise RuntimeError("Version number hasn't been set; can't get items from Data Dragon.")

        if self._champions is None:
            file_path = f"cdn/{self._version_number}/data/en_US/champion.json"
            self.get_file(file_path)
            champion_data = self._read_json_file(file_path)
            self._champions = {details["key"]: Champion(details["key"], details["id"], details["name"], f"cdn/{self._version_number}/img/champion/{details["image"]["full"]}") for details in champion_data["data"].values()}
                
        champion_details = self._champions.get(str(key))
        if champion_details is None:
            raise ValueError(f"Champion key Not Found: {key}")
        #self.get_file(champion_details.icon_path)

        if len(champion_details.skins) == 0:
            champ_file_path = f"cdn/{self._version_number}/data/en_US/champion/{champion_details.id}.json"
            self.get_file(champ_file_path)
            champion_data = self._read_json_file(champ_file_path)
            for skin in champion_data["data"][champion_details.id]["skins"]:
                if "parentSkin" not in skin:
                    champion_details.skins[str(skin["num"])] = Asset(str(skin["num"]), skin["name"], f"cdn/img/champion/centered/{champion_details.id}_{skin["num"]}.jpg")

        return champion_details

    
    def get_item_details(self, item_id: str) -> Asset:
        ''' Gets the details of an item from the item id

        Args:
            item_id: Item Id

        Raises:
            RuntimeError: Version number hasn't been previously set.
            ValueError: Item Id is not found.
        '''

        if str(item_id) != "0":
            if self._version_number == "":
                raise RuntimeError("Version number hasn't been set; can't get items from Data Dragon.")

            if self._items is None:
                file_path = f"cdn/{self._version_number}/data/en_US/item.json"
                self.get_file(file_path)
                item_data = self._read_json_file(file_path)
                self._items = {my_item_id: Asset(my_item_id, details["name"], f"cdn/{self._version_number}/img/item/{details["image"]["full"]}") for my_item_id, details in item_data["data"].items()}

            item_details = self._items.get(str(item_id))
            if item_details is None:
                raise ValueError(f"Item Id Not Found: {item_id}")
            #self.get_file(item_details.icon_path)
        else:
            item_details = Asset("0", "None", "")

        return item_details

    def get_summoner_spell_details(self, summoner_spell_id: str) -> Asset:
        ''' Gets the details of a summoner spell from the summoner spell id
        
        Args:
            summoner_spell_id: Summoner spell id

        Raises:
            RuntimeError: Version number hasn't been previously set.
            ValueError: Summoner Spell Id is not found.
        '''
        if self._version_number == "":
            raise RuntimeError("Version number hasn't been set; can't get summoner spells from Data Dragon.")

        if self._summoner_spells is None:
            file_path = f"cdn/{self._version_number}/data/en_US/summoner.json"
            self.get_file(file_path)
            summoner_spell_data = self._read_json_file(file_path)
            self._summoner_spells = {spell["key"]: Asset(spell["key"], spell["name"], f"cdn/{self._version_number}/img/spell/{spell["image"]["full"]}") for spell in summoner_spell_data["data"].values()}

        summoner_spell_details = self._summoner_spells.get(str(summoner_spell_id))
        if summoner_spell_details is None:
            raise ValueError(f"Summoner Spell Id Not Found: {summoner_spell_id}")
        #self.get_file(summoner_spell_details.icon_path)
        return summoner_spell_details

    # Runes URL: https://ddragon.leagueoflegends.com/cdn/16.23.1/data/en_US/runesReforged.json

    def get_rune_details(self, rune_id: str) -> Asset:
        ''' Gets the details of a rune from the rune id
                
        Args:
            rune_id: Rune id

        Raises:
            RuntimeError: Version number hasn't been previously set.
            ValueError: Rune Id is not found.
        '''

        if self._version_number == "":
            raise RuntimeError("Version number hasn't been set; can't get summoner spells from Data Dragon.")

        if self._runes is None:
            file_path = f"cdn/{self._version_number}/data/en_US/runesReforged.json"
            self.get_file(file_path)
            rune_data = self._read_json_file(file_path)

            self._runes = dict[str, Asset]()
            for rune_path in rune_data:
                self._runes[str(rune_path["id"])] = Asset(str(rune_path["id"]), rune_path["name"], f"cdn/img/{rune_path["icon"]}")
                for slot in rune_path["slots"]:
                    for rune in slot["runes"]:
                        self._runes[str(rune["id"])] = Asset(str(rune["id"]), rune["name"], f"cdn/img/{rune["icon"]}")

            # Hardcoded rune shard data which is not available in data dragon
            # https://darkintaqt.com/blog/perk-ids
            self._runes["5001"] = Asset("5001", "Health Scaling", f"cdn/img/perk-images/StatMods/StatModsHealthPlusIcon.png")
            self._runes["5005"] = Asset("5005", "Attack Speed", f"cdn/img/perk-images/StatMods/StatModsAttackSpeedIcon.png")
            self._runes["5007"] = Asset("5007", "Ability Haste", f"cdn/img/perk-images/StatMods/StatModsCDRScalingIcon.png")
            self._runes["5008"] = Asset("5008", "Adaptive Force", f"cdn/img/perk-images/StatMods/StatModsAdaptiveForceIcon.png")
            self._runes["5010"] = Asset("5010", "Move Speed", f"cdn/img/perk-images/StatMods/StatModsMovementSpeedIcon.png")
            self._runes["5011"] = Asset("5011", "Health", f"cdn/img/perk-images/StatMods/StatModsHealthScalingIcon.png")
            self._runes["5013"] = Asset("5013", "Tenacity and Slow Resist", f"cdn/img/perk-images/StatMods/StatModsTenacityIcon.png")

        rune_details = self._runes.get(str(rune_id))
        if rune_details is None:
            raise ValueError(f"Rune Id Not Found: {rune_id}")
        return rune_details
        

    def get_file(self, file_path: str) -> Path:
        ''' Check if requested file exists in the cache and downloads it from Data Dragon if necessary.

        Args:
            file_path: Path of file to get.
                This is a relative path from the root folder/URL and is the same in both
                Data Dragon and the cache folder.

         Returns:
            Path object for file in cache
        '''
        destination_path = self._get_cache_path(file_path)
        if not destination_path.is_file(): # need to add file create/modified date logic
            response = requests.get(f"{self._base_url}/{file_path}")
            response.raise_for_status()
            destination_path.parent.mkdir(parents=True, exist_ok=True)
            destination_path.write_bytes(response.content)

        return destination_path

    def _get_cache_path(self, file_path:str) -> Path:
        return Path(f"{self._cache_path}/{file_path}")

    def _read_json_file(self, file_path: str) -> Any:
        with open(self._get_cache_path(file_path)) as file: data = json.load(file)
        return data