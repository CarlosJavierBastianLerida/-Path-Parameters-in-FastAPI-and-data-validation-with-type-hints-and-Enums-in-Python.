from fastapi import FastAPI, HTTPException
from enum import Enum

app = FastAPI()

class GenreURLChoices(Enum):
    HEAVY_METAL = 'Heavy-metal'
    BREAKBEAT = 'Breakbeat'
    ROCK_TRANSGRESIVO = 'Rock transgresivo'
    HIP_HOP = 'Hip-Hop'


BANDS = [
    {'id':1, 'name': 'Metallica', 'genre': 'Heavy-metal'},
    {'id':2, 'name': 'Distortionz', 'genre': 'Breakbeat'},
    {'id':3, 'name': 'Extremoduro', 'genre': 'Rock transgresivo'},
    {'id':4, 'name': 'Violadores del verso', 'genre': 'Hip-Hop'},
]

@app.get('/bands')
async def bands() -> list[dict]:
    return BANDS

@app.get('/bands/{band_id}', status_code=206)
async def band(band_id: int) -> dict:
    band = next((b for b in BANDS if b['id'] == band_id), None)
    if band is None:
        # status code 404
        raise HTTPException(status_code=404, detail='Band not found')
    return band

@app.get('/bands/genre/{genre}')
async def bands_for_genre(genre: GenreURLChoices) -> list[dict]:
    return[
        b for b in BANDS if b['genre'].lower() == genre.value
    ]

