# Роликтің дауысы: Microsoft Edge TTS, kk-KZ-DauletNeural. python3 voice.py <шығыс папка> <pitch>
import asyncio,edge_tts,subprocess,json,sys,os
O,P=os.path.abspath(sys.argv[1]),sys.argv[2]
L=[(.6,4.8,"Айгүл апа бесінші қабатта жалғыз тұрады."),(5.1,9.8,"Бүгін лифт істемейді, ал дәрісі таусылып қалды."),(10.8,14.5,"Екі көше әрі, студент Арман бос отыр."),(14.8,19.8,"Көмектескісі келеді, бірақ кімге керек екенін білмейді."),(20.4,22.9,"Осы екеуін не байланыстырады?"),(24.2,28.8,"«Жанында». Көмек бір хабарлама жерде!"),(30,33.6,"Апа өз сөзімен жазады."),(34.0,36.4,"Модель оның мағынасын түсінеді."),(36.7,42.6,"Содан кейін дағдысы сай, уақыты бос, жақын жердегі еріктіні ұсынады."),(43.9,46.6,"Арманға хабарлама келеді."),(47.4,50.8,"Бір батырма, және ол жолда!"),(57.2,63.6,"Апаға дәрімен бірге, әңгімелесетін адам да келді."),(64.7,70.7,"Қазақстанда еріктілер алты жылда он есе көбейіп, бес жүз мың адамнан асты."),(71.3,74.0,"Жасанды интеллект ұсынады, адам шешеді."),(74.8,77.6,"Сіз бүгін кімге көмектесесіз?")]
async def one(i,a,b,t):
    for r in (-4,4,12,20,28):
        m=f'{O}/{i}.mp3';w=f'{O}/{i}.wav'
        await edge_tts.Communicate(t,'kk-KZ-DauletNeural',rate=f'{r:+d}%',pitch=P,proxy=os.environ.get('HTTPS_PROXY')).save(m)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',m,'-af','silenceremove=1:0:-45dB,areverse,silenceremove=1:0:-45dB,areverse,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:makeup=2,alimiter=limit=0.9','-ac','1','-ar','44100',w],check=True)
        d=(os.path.getsize(w)-78)/88200
        if d<=b-a: break
    return i,round(d,2),round(b-a,2),r
async def main():
    os.makedirs(O,exist_ok=True)
    for i,(a,b,t) in enumerate(L): print(*await one(i,a,b,t),flush=True)
    json.dump([[l[0],f'{O}/{i}.wav'] for i,l in enumerate(L)],open(O+'/list.json','w'))
asyncio.run(main())
