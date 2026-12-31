from flask import Flask, render_template, abort
import os
app=Flask(__name__)
WHATSAPP = "4797283304"
PRODUCTS=[{"name":"جواكر","desc":"أدخل معرف اللاعب عند التواصل","image":"jawaker.svg"},{"name":"ببجي موبايل","desc":"شحن UC","image":"pubg.svg"},{"name":"فري فاير","desc":"شحن الجواهر","image":"freefire.svg"}]
PAGES={"games":("شحن الألعاب","اختر لعبتك المفضلة"),"apps":("شحن التطبيقات","تواصل معنا لمعرفة الخدمات المتوفرة"),"payment":("الدفع","تواصل معنا لمعرفة طريقة الدفع قبل التحويل"),"track":("تتبع الطلب","تواصل معنا مع رقم طلبك"),"contact":("اتصل بنا","خدمة العملاء عبر واتساب"),"privacy":("الخصوصية والشروط","تأكد من بيانات الطلب قبل الدفع")}
@app.route("/")
def home(): return render_template("page.html",key="home",title="مرحباً بكم في سوريا ستور",desc="متجرك لشحن الألعاب والخدمات الرقمية",products=PRODUCTS,whatsapp=WHATSAPP)
@app.route("/<key>")
def page(key):
    if key not in PAGES: abort(404)
    return render_template("page.html",key=key,title=PAGES[key][0],desc=PAGES[key][1],products=PRODUCTS,whatsapp=WHATSAPP)
@app.route("/health")
def health(): return "ok"
if __name__=="__main__": app.run()
