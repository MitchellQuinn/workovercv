# Static evidence fixture. Never execute this sample.
def split_by_unit(rows):
    return [r for r in rows if r["unit"] == "held_out"]
