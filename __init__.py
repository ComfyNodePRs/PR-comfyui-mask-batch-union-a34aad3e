import torch


class MaskBatchUnion:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "masks": ("MASK",),
                "mode": (["max", "sum_clamp"], {"default": "max"}),
            }
        }

    RETURN_TYPES = ("MASK",)
    FUNCTION = "execute"
    CATEGORY = "mask"

    def execute(self, masks, mode):
        if masks.ndim == 2:
            masks = masks.unsqueeze(0)
        flat = masks.reshape(-1, masks.shape[-2], masks.shape[-1])
        if mode == "sum_clamp":
            out = flat.sum(dim=0, keepdim=True).clamp(0.0, 1.0)
        else:
            out = flat.amax(dim=0, keepdim=True)
        return (out,)


NODE_CLASS_MAPPINGS = {"MaskBatchUnion": MaskBatchUnion}
NODE_DISPLAY_NAME_MAPPINGS = {"MaskBatchUnion": "Mask Batch Union"}
