import os, sqlite3, secrets
from flask import Flask,request,session,redirect,render_template_string,abort
from werkzeug.security import check_password_hash
app=Flask(__name__)
app.secret_key=os.environ['SECRET_KEY']
PASSWORD_HASH=os.environ['ADMIN_PASSWORD_HASH']
DB=os.environ.get('DB_PATH','store.db')
def db():
 c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
with db() as c:c.execute('CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, game TEXT, player TEXT, package TEXT, ref TEXT, status TEXT DEFAULT "بانتظار المراجعة")')
BASE="""<html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>سوريا ستور</title><style>body{background:#142923;color:#fff;font:18px system-ui;max-width:650px;margin:auto;padding:24px}input,select,button{display:block;padding:12px;margin:12px 0;width:100%;box-sizing:border-box}button{background:#07886c;color:white;border:0}a{color:#e4c47c}</style><h1>🇸🇾 سوريا ستور</h1>{% block body %}{% endblock %}</html>"""
from jinja2 import DictLoader
app.jinja_loader=DictLoader({'base':BASE,'home':"""{% extends 'base' %}{% block body %}<p>طلب شحن تجريبي — لا تحول أموالاً حتى تفعيل المتجر</p><form method=post><label>اللعبة<select name=game><option>جواكر</option><option>ببجي</option></select></label><label>معرّف اللاعب<input name=player required></label><label>الباقة<input name=package required placeholder="الباقة المطلوبة"></label><label>رقم التحويل<input name=ref required></label><button>إرسال الطلب</button></form><a href="/admin">الإدارة</a>{% endblock %}""",'login':"""{% extends 'base' %}{% block body %}<form method=post><input type=password name=password required><button>دخول</button></form>{% endblock %}""",'admin':"""{% extends 'base' %}{% block body %}<h2>الطلبات</h2>{% for o in orders %}<p>{{o['id']}} — {{o['game']}} — {{o['player']}} — {{o['package']}} — {{o['ref']}} — {{o['status']}}</p><form method=post action="/status/{{o['id']}}"><select name=status><option>مكتمل</option><option>مرفوض</option><option>بانتظار المراجعة</option></select><button>تحديث</button></form>{% endfor %}{% endblock %}"""})
@app.route('/',methods=['GET','POST'])
def home():
 if request.method=='POST':
  v=[request.form.get(k,'').strip() for k in ('game','player','package','ref')]
  if not all(v) or any(len(x)>100 for x in v) or v[0] not in ('جواكر','ببجي'):abort(400)
  with db() as c:c.execute('INSERT INTO orders(game,player,package,ref) VALUES(?,?,?,?)',v)
  return 'تم استلام الطلب للمراجعة'
 return render_template_string(app.jinja_loader.get_source(app.jinja_env,'home')[0])
@app.route('/admin',methods=['GET','POST'])
def admin():
 if request.method=='POST':
  if not check_password_hash(PASSWORD_HASH,request.form.get('password','')):abort(403)
  session['admin']=True
 if not session.get('admin'):return render_template_string(app.jinja_loader.get_source(app.jinja_env,'login')[0])
 with db() as c: orders=c.execute('SELECT * FROM orders ORDER BY id DESC').fetchall()
 return render_template_string(app.jinja_loader.get_source(app.jinja_env,'admin')[0],orders=orders)
@app.post('/status/<int:id>')
def status(id):
 if not session.get('admin'):abort(403)
 status=request.form.get('status')
 if status not in ('مكتمل','مرفوض','بانتظار المراجعة'):abort(400)
 with db() as c:c.execute('UPDATE orders SET status=? WHERE id=?',(status,id))
 return redirect('/admin')
