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

        # Add player champion block

        player_block_width = stats_background_width - role_icon_width - left_padding - 10
        player_block_height = role_icon_height
        player_block_left = thumbnail_width - stats_background_width + left_padding

        match match_results.player.team:
            case "Red":
                player_block_color = (255, 200, 200, 200)
            case "Blue":
                player_block_color = (200, 200, 255, 200)
            case _:
                raise ValueError(f"Player team is invalid: {match_results.player.team}")

        player_block = Image.new("RGBA", (player_block_width, player_block_height), player_block_color)

        player_block_icon = Image.open(self._ddragon.get_file(match_results.player.champion.icon_path)).resize((role_icon_width, role_icon_height)) # type: ignore[reportUnknownMemberType]
        player_block.paste(player_block_icon, (0, 0))

        draw_player_text = ImageDraw.Draw(player_block)
        player_font = ImageFont.truetype("arialbd.ttf", 96)
        player_text_center_x = role_icon_width + (player_block_width - role_icon_width) / 2
        player_text_center_y = player_block_height / 2
        draw_player_text.text((player_text_center_x, player_text_center_y),
                              match_results.player.champion.name,
                              font=player_font, fill="black", anchor="mm")

        thumbnail.alpha_composite(player_block, (player_block_left, top_padding))
        
        # Return completed thumbnail object

        return thumbnail

    