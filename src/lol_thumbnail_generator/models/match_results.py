class MatchResults:
    def __init__(self, match_id, version_number, blue_team, red_team, player):
        self.match_id = match_id
        self.version_number = version_number
        self.blue_team = blue_team
        self.red_team = red_team
        self.player = player

    def get_match_summary(self):
        match_summary = f"""Match ID: {self.match_id}
Version Number: {self.version_number}
Blue Top: {self.blue_team.top.game_name}#{self.blue_team.top.tagline}: {self.blue_team.top.champion[1]}
Blue Jungle: {self.blue_team.jungle.game_name}#{self.blue_team.jungle.tagline}: {self.blue_team.jungle.champion[1]}
Blue Mid: {self.blue_team.mid.game_name}#{self.blue_team.mid.tagline}: {self.blue_team.mid.champion[1]}
Blue Bot: {self.blue_team.bot.game_name}#{self.blue_team.bot.tagline}: {self.blue_team.bot.champion[1]}
Blue Support: {self.blue_team.support.game_name}#{self.blue_team.support.tagline}: {self.blue_team.support.champion[1]}
Red Top: {self.red_team.top.game_name}#{self.red_team.top.tagline}: {self.red_team.top.champion[1]}
Red Jungle: {self.red_team.jungle.game_name}#{self.red_team.jungle.tagline}: {self.red_team.jungle.champion[1]}
Red Mid: {self.red_team.mid.game_name}#{self.red_team.mid.tagline}: {self.red_team.mid.champion[1]}
Red Bot: {self.red_team.bot.game_name}#{self.red_team.bot.tagline}: {self.red_team.bot.champion[1]}
Red Support: {self.red_team.support.game_name}#{self.red_team.support.tagline}: {self.red_team.support.champion[1]}

Results for {self.player.game_name}#{self.player.tagline}:
Champion: {self.player.champion}
Team: {self.player.team}
Role: {self.player.role}
KDA: {self.player.kills}/{self.player.deaths}/{self.player.assists}
CS/min: {self.player.cs_per_min}
Item 1: {self.player.item1.id}, {self.player.item1.value}
Item 2: {self.player.item2.id}, {self.player.item2.value}
Item 3: {self.player.item3.id}, {self.player.item3.value}
Item 4: {self.player.item4.id}, {self.player.item4.value}
Item 5: {self.player.item5.id}, {self.player.item5.value}
Item 6: {self.player.item6.id}, {self.player.item6.value}
Trinket: {self.player.trinket.id}, {self.player.trinket.value}
Role Bound Item {self.player.role_bound_item.id}, {self.player.role_bound_item.value}
Summoner Spell 1: {self.player.summoner_spell1.id}, {self.player.summoner_spell1.value}
Summoner Spell 2: {self.player.summoner_spell2.id}, {self.player.summoner_spell2.value}
Primary Rune Path: {self.player.primary_path}
Keystone Rune: {self.player.keystone}
Primary Rune 1: {self.player.primary_rune1}
Primary Rune 2: {self.player.primary_rune2}
Primary Rune 3: {self.player.primary_rune3}
Secondary Rune Path: {self.player.secondary_path}
Secondary Rune 1: {self.player.secondary_rune1}
Secondary Rune 2: {self.player.secondary_rune2}
Shard 1: {self.player.shard1}
Shard 2: {self.player.shard2}
Shard 3: {self.player.shard3}"""
        return match_summary