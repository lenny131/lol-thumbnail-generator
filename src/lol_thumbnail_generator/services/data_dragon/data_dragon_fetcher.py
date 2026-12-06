from datetime import datetime
from pathlib import Path
import json
import requests

class DataDragonFetcher:
    def __init__(self, base_url, cache_path):
        self.base_url = base_url.rstrip("/\\")
        self.cache_path = cache_path.rstrip("/\\")
        self.version_number = ""
        self.items = None
        self.summoner_spells = None

    def set_version(self, match_version_number):
        match_version_split = match_version_number.split(".")
        if len(match_version_split) < 2:
            raise ValueError(f"Invalid match version number: {match_version_number}")

        file_path = "api/versions.json"
        self._download_file(file_path)
        versions = self._read_json_file(file_path)

        for version_number in versions:
            version_split = version_number.split(".")
            if len(version_split) > 2 and match_version_split[0] == version_split[0] and match_version_split[1] == version_split[1]:
                self.version_number = version_number
                return

        raise ValueError(f"Can't find match version number in Data Dragon: {match_version_number}")

    def get_item_name(self, item_id):
        if self.version_number == "":
            raise RuntimeError("Version number hasn't been set; can't get items from Data Dragon.")

        if self.items is None:
            file_path = f"cdn/{self.version_number}/data/en_US/item.json"
            self._download_file(file_path)
            item_data = self._read_json_file(file_path)
            self.items = {my_item_id: details["name"] for my_item_id, details in item_data["data"].items()}

        item_name = self.items.get(str(item_id))
        if item_name is None:
            item_name = "Not Found"
        return item_name

    def get_summoner_spell_name(self, summoner_spell_id):
        if self.version_number == "":
            raise RuntimeError("Version number hasn't been set; can't get summoner spells from Data Dragon.")

        if self.summoner_spells is None:
            file_path = f"cdn/{self.version_number}/data/en_US/summoner.json"
            self._download_file(file_path)
            summoner_spell_data = self._read_json_file(file_path)
            self.summoner_spells = {spell["key"]: spell["name"] for spell in summoner_spell_data["data"].values()}

        summoner_spell_name = self.summoner_spells.get(str(summoner_spell_id))
        if summoner_spell_name is None:
            summoner_spell_name = "Not Found"
        return summoner_spell_name

    # Runes URL: https://ddragon.leagueoflegends.com/cdn/16.23.1/data/en_US/runesReforged.json


    def _download_file(self, file_path):
        destination_path = self._get_cache_path(file_path)
        if not destination_path.is_file(): # need to add file create/modified date logic
            response = requests.get(f"{self.base_url}/{file_path}")
            response.raise_for_status()
            destination_path.parent.mkdir(parents=True, exist_ok=True)
            destination_path.write_bytes(response.content)

    def _get_cache_path(self, file_path):
        return Path(f"{self.cache_path}/{file_path}")

    def _read_json_file(self, file_path):
        with open(self._get_cache_path(file_path)) as file: data = json.load(file)
        return data