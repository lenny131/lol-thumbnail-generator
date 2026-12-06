from lol_thumbnail_generator.services.data_dragon.data_dragon_fetcher import DataDragonFetcher
from lol_thumbnail_generator.services.match_data_importer.file_match_data_importer import FileMatchDataImporter
from pathlib import Path
import sys
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtCore import QObject, Slot, Property, Signal

class Backend(QObject):
    def __init__(self):
        super().__init__()
        self.match_results = None
        self.ddragon = DataDragonFetcher("https://ddragon.leagueoflegends.com/", f"{Path(__file__).resolve().parent}/ddragon_cache/")

    @Slot(str, str, str, str, result=str)
    def get_match_results(self, api_key, match_id, game_name, tagline):
        importer = FileMatchDataImporter(f"{Path(__file__).resolve().parent}/sample_match_data.json", game_name, tagline)
        self.match_results = importer.get_results()
        self.ddragon.set_version(self.match_results.version_number)

        # Get item names

        self.match_results.player.item1.value = self.ddragon.get_item_name(self.match_results.player.item1.id)
        self.match_results.player.item2.value = self.ddragon.get_item_name(self.match_results.player.item2.id)
        self.match_results.player.item3.value = self.ddragon.get_item_name(self.match_results.player.item3.id)
        self.match_results.player.item4.value = self.ddragon.get_item_name(self.match_results.player.item4.id)
        self.match_results.player.item5.value = self.ddragon.get_item_name(self.match_results.player.item5.id)
        self.match_results.player.item6.value = self.ddragon.get_item_name(self.match_results.player.item6.id)
        self.match_results.player.trinket.value = self.ddragon.get_item_name(self.match_results.player.trinket.id)
        self.match_results.player.role_bound_item.value = self.ddragon.get_item_name(self.match_results.player.role_bound_item.id)

        # Get summoner spell names

        self.match_results.player.summoner_spell1.value = self.ddragon.get_summoner_spell_name(self.match_results.player.summoner_spell1.id)
        self.match_results.player.summoner_spell2.value = self.ddragon.get_summoner_spell_name(self.match_results.player.summoner_spell2.id)

        return self.match_results.get_match_summary()

if __name__ == "__main__":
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


