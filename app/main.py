import os, shutil, subprocess, tempfile, zipfile, time
from flask import Flask, request, jsonify, render_template_string
from classifier import scan_dir, summarize, model

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024
model()  # nạp/huấn luyện mô hình lúc khởi động

PAGE = """<!doctype html><meta charset=utf-8><title>Nhận diện mã nguồn – Nhóm 11</title>
<style>body{font-family:Times New Roman,serif;max-width:900px;margin:30px auto;padding:0 16px}input,button{font-size:16px;padding:6px}
table{border-collapse:collapse;width:100%;margin-top:12px}td,th{border:1px solid #999;padding:4px 8px;font-size:14px}
.PROJECT{background:#dff5df}.VENDORED{background:#ffe9c7}.GENERATED{background:#dbe8ff}.REVIEW{background:#ffd9d9}.bar{height:22px;display:flex}</style>
<h2>Nhận diện mã nguồn do sinh viên tự viết</h2>
<p>Dán URL kho Git công khai <b>hoặc</b> tải lên tệp .zip:</p>
<input id=url size=50 placeholder="https://github.com/user/repo"> <button onclick="go()">Phân tích URL</button><br><br>
<input type=file id=zip> <button onclick="up()">Phân tích zip</button> <span id=st></span>
<div id=out></div>
<script>
async function show(r){const j=await r.json();document.getElementById('st').textContent='';if(j.error){out.textContent=j.error;return}
const s=j.summary,c={PROJECT:'#5cb85c',VENDORED:'#f0ad4e',GENERATED:'#5b8def',REVIEW:'#d9534f'};
let h='<h3>Tổng '+s.total+' tệp – PROJECT '+(s.project_ratio*100).toFixed(1)+'% ('+j.seconds+' s)</h3><div class=bar>';
for(const k of ['PROJECT','VENDORED','GENERATED','REVIEW'])h+='<div title="'+k+'" style="flex:'+s[k]+';background:'+c[k]+'"></div>';
h+='</div><p>'+['PROJECT','VENDORED','GENERATED','REVIEW'].map(k=>k+': '+s[k]).join(' | ')+'</p><table><tr><th>Tệp<th>Nhãn<th>Tin cậy<th>Lý do';
for(const r of j.files.slice(0,300))h+='<tr class='+r.label+'><td>'+r.path+'<td>'+r.label+'<td>'+r.confidence+'<td>'+r.reason;
out.innerHTML=h+'</table>'}
function busy(){st.textContent='Đang phân tích...'}
async function go(){busy();show(await fetch('/analyze',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({repo_url:url.value})}))}
async function up(){busy();const f=new FormData();f.append('file',zip.files[0]);show(await fetch('/analyze',{method:'POST',body:f}))}
</script>"""

@app.get("/")
def index(): return render_template_string(PAGE)

@app.get("/health")
def health(): return {"status": "ok"}

@app.post("/analyze")
def analyze():
    t0 = time.time(); tmp = tempfile.mkdtemp()
    try:
        if "file" in request.files:
            zp = os.path.join(tmp, "u.zip"); request.files["file"].save(zp)
            root = os.path.join(tmp, "src")
            with zipfile.ZipFile(zp) as z:
                for m in z.namelist():
                    if m.startswith("/") or ".." in m.split("/"): return jsonify(error="zip không hợp lệ"), 400
                z.extractall(root)
        else:
            url = (request.get_json(silent=True) or {}).get("repo_url", "")
            if not url.startswith("https://github.com/") and not url.startswith("https://gitlab.com/"):
                return jsonify(error="Chỉ chấp nhận URL https://github.com/... hoặc https://gitlab.com/..."), 400
            root = os.path.join(tmp, "repo")
            r = subprocess.run(["git", "clone", "--depth", "1", url, root], capture_output=True, timeout=120)
            if r.returncode: return jsonify(error="Không clone được kho (kho riêng tư hoặc URL sai)"), 400
        files = scan_dir(root)
        return jsonify(summary=summarize(files), files=files, seconds=round(time.time() - t0, 2))
    except subprocess.TimeoutExpired: return jsonify(error="Quá thời gian clone"), 504
    except zipfile.BadZipFile: return jsonify(error="Tệp không phải zip"), 400
    finally: shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__": app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
