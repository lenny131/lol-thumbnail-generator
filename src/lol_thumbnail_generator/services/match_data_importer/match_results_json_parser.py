from lol_thumbnail_generator.models.id_value import IdValue
from lol_thumbnail_generator.models.match_results import MatchResults
from lol_thumbnail_generator.models.team_results import TeamResults
from lol_thumbnail_generator.models.participant_results import ParticipantResults


class MatchResultsJsonParser:
    def __init__(self, data, player_name, player_tagline):
        self._data = data
        self.player_name = player_name
        self.player_tagline = player_tagline

    def get_match_results(self):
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

            lane_cs = participant["totalMinionsKilled"]
            jungle_cs = participant["neutralMinionsKilled"]
            total_cs = lane_cs + jungle_cs

            # Calculate CS per minute
            duration_minutes = self._data["info"]["gameDuration"] / 60
            cs_per_min = total_cs / duration_minutes
            
            newParticipant = ParticipantResults(participant["riotIdGameName"], participant["riotIdTagline"], (participant["championId"], participant["championName"]),
                                                team, role, participant["kills"], participant["deaths"], participant["assists"],
                                                IdValue(participant["item0"], ""), IdValue(participant["item1"], ""), IdValue(participant["item2"], ""),
                                                IdValue(participant["item3"], ""), IdValue(participant["item4"], ""), IdValue(participant["item5"], ""),
                                                IdValue(participant["item6"], ""), IdValue(participant["roleBoundItem"], ""),
                                                cs_per_min, IdValue(participant["summoner1Id"], ""), IdValue(participant["summoner2Id"], ""),
                                                (participant["perks"]["styles"][0]["style"], ""), (participant["perks"]["styles"][0]["selections"][0]["perk"], ""),
                                                (participant["perks"]["styles"][0]["selections"][1]["perk"], ""), (participant["perks"]["styles"][0]["selections"][2]["perk"], ""),
                                                (participant["perks"]["styles"][0]["selections"][3]["perk"], ""), (participant["perks"]["styles"][1]["style"], ""),
                                                (participant["perks"]["styles"][1]["selections"][0]["perk"], ""), (participant["perks"]["styles"][1]["selections"][1]["perk"], ""),
                                                (participant["perks"]["statPerks"]["offense"], ""), (participant["perks"]["statPerks"]["flex"], ""),
                                                (participant["perks"]["statPerks"]["defense"], "")) 

            if (newParticipant.game_name == self.player_name and newParticipant.tagline == self.player_tagline):
                player = newParticipant

            
            
            match participant["teamPosition"]:
                case "TOP":
                    match participant["teamId"]:
                        case 100:
                            blue_top = newParticipant
                        case 200:
                            red_top = newParticipant
                case "JUNGLE":
                    match participant["teamId"]:
                        case 100:
                            blue_jungle = newParticipant
                        case 200:
                            red_jungle = newParticipant
                case "MIDDLE":
                    match participant["teamId"]:
                        case 100:
                            blue_mid = newParticipant
                        case 200:
                            red_mid = newParticipant
                case "BOTTOM":
                    match participant["teamId"]:
                        case 100:
                            blue_bot = newParticipant
                        case 200:
                            red_bot = newParticipant
                case "UTILITY":
                    match participant["teamId"]:
                        case 100:
                            blue_support = newParticipant
                        case 200:
                            red_support = newParticipant

        blue_team = TeamResults(blue_top, blue_jungle, blue_mid, blue_bot, blue_support)
        red_team = TeamResults(red_top, red_jungle, red_mid, red_bot, red_support)

        return MatchResults(self._data["metadata"]["matchId"], self._data["info"]["gameVersion"], blue_team, red_team, player)