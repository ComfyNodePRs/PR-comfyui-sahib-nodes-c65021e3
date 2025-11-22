from inspect import cleandoc

RESOLUTIONS = {
    "Wan 2.2": {
        "(16:9) 832x480": (832, 480),
        "(16:9) 1280x720": (1280, 720),
    },
    "Qwen Image / Qwen Image Edit": {
        "(1:1) 1328x1328": (1328, 1328),
        "(16:9) 1664x928": (1664, 928),
        "(4:3) 1472x1104": (1472, 1104),
        "(3:2) 1584x1056": (1584, 1056),
    },
}

class ChooseResolution:
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "model": (list(RESOLUTIONS.keys()),),
                "resolution": ([
                    "(16:9) 832x480",
                    "(16:9) 1280x720",
                    "(1:1) 1328x1328",
                    "(16:9) 1664x928",
                    "(4:3) 1472x1104",
                    "(3:2) 1584x1056",
                ],),
                "invert": ("BOOLEAN",),
                "use_custom": ("BOOLEAN",),
                "custom_width": ("INT", { "default": 1024 }),
                "custom_height": ("INT", { "default": 1024 }),
            },
        }

    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")
    FUNCTION = "get_width_and_height"
    CATEGORY = "comfyui-sahib-nodes"

    def get_width_and_height(self, model, resolution, invert, use_custom, custom_width, custom_height):
        if use_custom:
            width = custom_width if not invert else custom_height
            height = custom_height if not invert else custom_width
            return (width, height)
        else:
            width_index = 0 if not invert else 1
            height_index = 1 if not invert else 0

            return (
                RESOLUTIONS[model][resolution][width_index],
                RESOLUTIONS[model][resolution][height_index],
            )

NODE_CLASS_MAPPINGS = {
    "ChooseResolution": ChooseResolution
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ChooseResolution": "Choose Resolution"
}
