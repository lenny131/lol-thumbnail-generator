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

# Third-Party Library Imports

from PIL import Image, ImageDraw, ImageFont

# Local Project Imports

from lol_thumbnail_generator.models.asset import Asset
from lol_thumbnail_generator.models.match_results import MatchResults
from lol_thumbnail_generator.models.participant_results import ParticipantResults
from lol_thumbnail_generator.services.data_dragon.data_dragon_fetcher import DataDragonFetcher


class ThumbnailGenerator:
    ''' Generates thumbnails for League of Legends YouTube videos based on match results. '''

    def __init__(self, data_dragon_fetcher: DataDragonFetcher, images_path: str) -> None:
        ''' Initializes a new ThumbnailGenerator object. 
        
        Args:
            data_dragon_fetcher: DataDragonFetcher object
            images_path: Path to locally stored images
        '''
        self._ddragon = data_dragon_fetcher
        self._images_path = images_path

    def generate_thumbnail(self, match_results: MatchResults, selected_skin: Asset) -> Image.Image:
        ''' Generates a thumbnail based on match results. 
        
        Args:
            match_results: MatchResults object
            selected_skin: Used for background image

        Returns:
            Generated thumbnail as Image object

        '''

        # Thumbnail Size

        thumbnail_width = 1920
        thumbnail_height = 1080
        top_padding = 10
        right_padding = 10
        bottom_padding = 10
        left_padding = 10

        # Create new thumbnail object.

        thumbnail = Image.new("RGBA", (thumbnail_width, thumbnail_height), (0, 0, 0))

        # Add background for the player's selected champion/skin

        background = Image.open(self._ddragon.get_file(selected_skin.icon_path))
        thumbnail.paste(background.crop((500, 50, 1280, 450)).resize((thumbnail_width, thumbnail_height)), (0, 0)) # type: ignore[reportUnknownMemberType]

        # Add background for stats area

        stats_background_width = 1200
        stats_left = thumbnail_width - stats_background_width

        stats_background = Image.new("RGBA", (stats_background_width, thumbnail_height), (0, 0, 0, 200))
        thumbnail.alpha_composite(stats_background, (stats_left, 0))

        # Add role icon

        role_icon_path = ""
        role_icon_width = 200
        role_icon_height = 200

        match match_results.player.role:
            case "Top":
                role_icon_path = f"{self._images_path}/role_top.png"
            case "Jungle":
                role_icon_path = f"{self._images_path}/role_jungle.png"
            case "Mid":
                role_icon_path = f"{self._images_path}/role_middle.png"
            case "Bot":
                role_icon_path = f"{self._images_path}/role_bottom.png"
            case "Support":
                role_icon_path = f"{self._images_path}/role_support.png"
            case _:
                raise ValueError(f"Can't get role icon for invalid role: {match_results.player.role}")

        role_icon = Image.open(role_icon_path)
        thumbnail.alpha_composite(role_icon.resize((role_icon_width, role_icon_height)), # type: ignore[reportUnknownMemberType]
                                  (thumbnail_width - right_padding - role_icon_width, 
                                   top_padding)) 

        # Get colors for player and opponent blocks       
       
        match match_results.player.team:
            case "Red":
                player_block_color = (255, 200, 200, 200)
                opponent_block_color = (200, 200, 255, 200)
                opponent_team = match_results.blue_team
            case "Blue":
                player_block_color = (200, 200, 255, 200)
                opponent_block_color = (255, 200, 200, 200)
                opponent_team = match_results.red_team
            case _:
                raise ValueError(f"Player team is invalid: {match_results.player.team}")

        # Add player champion block

        player_block_width = stats_background_width - role_icon_width - left_padding - 10
        player_block_height = role_icon_height
        player_block_left = thumbnail_width - stats_background_width + left_padding

        player_block = self._generate_player_block(player_block_width, player_block_height, match_results.player, False, player_block_color)
        thumbnail.alpha_composite(player_block, (player_block_left, top_padding))

        # Get opponent

        match match_results.player.role:
            case "Top":
                opponent = opponent_team.top
            case "Jungle":
                opponent = opponent_team.jungle
            case "Mid":
                opponent = opponent_team.mid
            case "Bot":
                opponent = opponent_team.bot
            case "Support":
                opponent = opponent_team.support
            case _:
                raise ValueError(f"Invalid player role: {match_results.player.role}")

        # Add vs block

        vs_width = role_icon_width
        vs_height = role_icon_height
        vs_top = top_padding + player_block_height + 10
        vs_left = thumbnail_width - stats_background_width + left_padding
        
        vs_text_center_x = vs_left + (vs_width / 2)
        vs_text_center_y = vs_top + (vs_height / 2)
        self._draw_text(thumbnail, vs_text_center_x, vs_text_center_y, "VS", 96, "white", True)

        # Add opponent block

        opponent_block_top = vs_top
        opponent_block_left = vs_left + vs_width
        opponent_block_height = vs_height
        opponent_block_width = stats_background_width - vs_width - left_padding - 10

        opponent_block = self._generate_player_block(opponent_block_width, opponent_block_height, opponent, True, opponent_block_color)
        thumbnail.alpha_composite(opponent_block, (opponent_block_left, opponent_block_top))

        # Add stats (KDA and CS/min)

        stat_line_top = opponent_block_top + opponent_block_height + 20
        stat_line_left = thumbnail_width - stats_background_width + left_padding + 50
        kda = f"{match_results.player.kills}/{match_results.player.deaths}/{match_results.player.assists}"
        cs = f"{match_results.player.cs_per_min:.1f}"

        self._draw_text(thumbnail, stat_line_left, stat_line_top, "KDA:", 72, "yellow")
        self._draw_text(thumbnail, stat_line_left + 200, stat_line_top, kda, 72, "white")
        self._draw_text(thumbnail, stat_line_left + 600, stat_line_top, "CS/min:", 72, "yellow")
        self._draw_text(thumbnail, stat_line_left + 900, stat_line_top, cs, 72, "white")

        # Add Items

        items_top = stat_line_top + 100
        items_left = thumbnail_width - stats_background_width + left_padding + 50
        item_width = 180
        item_height = 180
        item_border = 4

        item1 = self._generate_icon_with_border(match_results.player.item1.icon_path, item_width, item_height, item_border)
        thumbnail.paste(item1, (items_left, items_top))

        item2 = self._generate_icon_with_border(match_results.player.item2.icon_path, item_width, item_height, item_border)
        thumbnail.paste(item2, (items_left + item_width, items_top))

        item3 = self._generate_icon_with_border(match_results.player.item3.icon_path, item_width, item_height, item_border)
        thumbnail.paste(item3, (items_left + item_width * 2, items_top))

        item4 = self._generate_icon_with_border(match_results.player.item4.icon_path, item_width, item_height, item_border)
        thumbnail.paste(item4, (items_left, items_top + item_height))

        item5 = self._generate_icon_with_border(match_results.player.item5.icon_path, item_width, item_height, item_border)
        thumbnail.paste(item5, (items_left + item_width, items_top + item_height))

        item6 = self._generate_icon_with_border(match_results.player.item6.icon_path, item_width, item_height, item_border)
        thumbnail.paste(item6, (items_left + item_width * 2, items_top + item_height))
        
        # Return completed thumbnail object

        return thumbnail

    def _generate_player_block(self, width: int, height: int, player: ParticipantResults, icon_on_right: bool, color: tuple[int, int, int, int]) -> Image.Image:
        ''' Generate Image for player block with champion icon and name. 
        
        Args:
            width: Player block width
            height: Player block height
            player: ParticipantResults object for the player
            icon_on_right: Control whether champion icon is on the right (or left if false)
            color: RGBA color
        
        Returns:
            Image object which can be pasted into main image.
        '''
        
        player_block = Image.new("RGBA", (width, height), color)

        # icon width and height are both the height of the player block (not a typo)
        icon_width = height
        icon_height = height

        player_block_icon = Image.open(self._ddragon.get_file(player.champion.icon_path)).resize((icon_width, icon_height)) # type: ignore[reportUnknownMemberType]
        
        if icon_on_right:
            player_block.paste(player_block_icon, (width - icon_width, 0))
            player_text_center_x = (width - icon_width) / 2
        else:
            player_block.paste(player_block_icon, (0, 0))
            player_text_center_x = icon_width + (width - icon_width) / 2

        player_text_center_y = height / 2

        self._draw_text(player_block, player_text_center_x, player_text_center_y,
                        player.champion.name, 96, "black", True)

        return player_block

    def _draw_text(self, image: Image.Image, x: float, y: float, text: str, size: int, color: str, is_centered: bool = False) -> None:
        ''' Draw text on an image

        Args:
            image: Image to draw on
            x: x coordinate of text
            y: y coordinate of text
            text: text to draw
            size: font size
            color: name of color
            is_centered:
                True: (x,y) is center of text
                False: (x,y) is left corner of text
        '''

        draw_text = ImageDraw.Draw(image)
        font = ImageFont.truetype("arialbd.ttf", size)

        if is_centered:
            draw_text.text((x, y), text, font=font, fill=color, anchor="mm")
        else:
            draw_text.text((x, y), text, font=font, fill=color)

    def _generate_icon_with_border(self, icon_path: str, width: int, height: int, border_size: int) -> Image.Image:
        ''' Generate icon with border from provided image path.

        Image will be downloaded from Data Dragon if necessary.
        
        Args:
            icon_path: Path to image file
            width: Icon width
            height: Icon height
            border_size: Size of border to add
        '''
        icon = Image.open(self._ddragon.get_file(icon_path)).resize((width, height)) # type: ignore[reportUnknownMemberType]
        icon_draw = ImageDraw.Draw(icon)
        icon_draw.rectangle([(0, 0), (width - 1, height - 1)], outline="white", width = border_size)
        return icon
