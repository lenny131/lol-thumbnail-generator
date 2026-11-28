class ParticipantResults:
    def __init__(self, game_name, tagline, champion, team, role, kills, deaths, assists,
                 item1, item2, item3, item4, item5, item6, trinket, role_bound_item,
                 cs_per_min, summoner_spell1, summoner_spell2,
                 primary_path, keystone, primary_rune1, primary_rune2, primary_rune3,
                 secondary_path, secondary_rune1, secondary_rune2,
                 shard1, shard2, shard3):
        self.game_name = game_name
        self.tagline = tagline
        self.champion = champion
        self.team = team
        self.role = role
        self.kills = kills
        self.deaths = deaths
        self.assists = assists
        self.item1 = item1
        self.item2 = item2
        self.item3 = item3
        self.item4 = item4
        self.item5 = item5
        self.item6 = item6
        self.trinket = trinket
        self.role_bound_item = role_bound_item
        self.cs_per_min = cs_per_min
        self.summoner_spell1 = summoner_spell1
        self.summoner_spell2 = summoner_spell2
        self.primary_path = primary_path
        self.keystone = keystone
        self.primary_rune1 = primary_rune1
        self.primary_rune2 = primary_rune2
        self.primary_rune3 = primary_rune3
        self.secondary_path = secondary_path
        self.secondary_rune1 = secondary_rune1
        self.secondary_rune2 = secondary_rune2
        self.shard1 = shard1
        self.shard2 = shard2
        self.shard3 = shard3