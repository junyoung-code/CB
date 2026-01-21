from fastapi import FastAPI
from callbot.routers import call_router

app = FastAPI(title="AI Callbot Server")

"""
[WHAT] 메인 진입점 (Entry Point)
- 정의: 프로그램이 시작되는 '대문'입니다.
- 역할: FastAPI 앱을 만들고, 우리가 만든 Router(안내 데스크)를 등록합니다.
"""

app.include_router(call_router.router, prefix="/call")

@app.get("/")
def health_check():
    """
    [Logic] 서버 생존 확인
    """
    return {"status": "ok", "message": "Callbot server is running!"}

if __name__ == "__main__":
    import uvicorn
    # 로컬에서 실행할 때: python -m callbot.main
    uvicorn.run(app, host="0.0.0.0", port=8000)
