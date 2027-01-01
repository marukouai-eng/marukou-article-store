import json
H2='<h2 style="margin:2.2em 0 0.8em;padding:0.55em 0.9em;background:#1d75a8;color:#fff;border-radius:999px;font-size:1.2em;line-height:1.5;">{}</h2>'
H3='<h3 style="margin:1.6em 0 0.6em;padding:0.2em 0 0.2em 0.6em;background:none !important;border-left:5px solid #5bb0e0;color:#1d75a8;font-size:1.1em;line-height:1.5;">{}</h3>'
P='<p style="margin:0 0 1.2em;line-height:1.9;">{}</p>'
UL='<ul style="margin:0 0 1.4em;padding-left:1.4em;line-height:1.9;">{}</ul>'
def sp(*a): return ''.join(f'<span style="display:inline-block;">{x}</span>' for x in a)
def fig(fn,alt,cap): return f'<p style="margin:0 0 0.4em;"><img src="{{{{IMG:{fn}}}}}" alt="{alt}" style="width:100%;height:auto;"></p><p style="margin:0 0 1.6em;font-size:0.85em;line-height:1.7;color:#555;">{cap}（説明用のイラストです。実際の施工写真ではありません）</p>'
def li(items): return UL.format(''.join(f'<li>{i}</li>' for i in items))
L=lambda p,t:f'<a href="https://maru-kou.jp/{p}">{t}</a>'
alt1='室外機の上げ下げが要る場所の図。1 屋上の防水工事、2 ベランダの防水工事、3 共用廊下の長尺シート・側溝の防水'
alt2='室外機の上げ下げと脱着の違いの図。A 上げ下げは配管をつないだまま少し持ち上げる・ずらす、B 脱着は配管を外して取り外す'
alt3='室外機の工事の前に確かめる所の図。A 配管・電線の動かせる長さ、B 台のブロックのまわりの防水、C 架台のサビ・ぐらつき'
c=[]
c.append('<div id="mk-kyoyobu" style="letter-spacing:normal;">')
c.append('<div style="margin:0 0 1.6em;padding:1em 1.1em;border:2px solid #1d75a8;border-radius:8px;background:#f3f8fc;"><p style="margin:0 0 0.5em;font-weight:bold;color:#1d75a8;">結論</p><p style="margin:0;line-height:1.9;">屋上やベランダの防水工事、共用廊下の長尺シートの張り替えでは、床に置かれた<strong>エアコンの室外機を動かして、その下まで施工する</strong>ことがあります。配管をつないだまま少し持ち上げたり、ずらしたりする<strong>「上げ下げ（移動）」</strong>で進めることがあり、配管を外して取り外す<strong>「脱着」</strong>とは、作業の中身も頼む先も変わります。見積もりでは、室外機の<strong>台数の数え方</strong>と、台数が変わったときに<strong>精算するかどうか</strong>、脱着を含むかを確かめます。室外機は入居者様のお部屋のエアコンにつながっているため、作業日と<strong>エアコンを止めていただく時間</strong>を前もってお知らせします。</p></div>')
c.append(P.format('屋上やベランダ、共用廊下の床を見ると、エアコンの室外機が直接床に置かれていたり、ブロックや鉄の台（架台）に載っていたりします。防水工事や長尺シートの工事は床の全体に施工するため、室外機が置かれたままでは、その下の床に手が届きません。ここでは、オーナー様・管理会社様に向けて、共用部の工事で室外機を動かすときの進め方と、見積書や入居者様へのお知らせで確かめたいことをまとめます。'))
c.append(H2.format(sp('室外機の上げ下げが','要る主な工事')))
c.append(fig('shitsugaiki-basho-zu.svg',alt1,'室外機を動かして施工することがある場所の例です。丸の数字は下の説明と対応しています。置き方や台数は建物ごとに違います。'))
c.append(li([
 '<strong>1 屋上の防水工事</strong>：屋上に並んだ室外機の下も、防水の層を新しくする範囲に入ります。台数が多い建物では、どの順番で動かすかを前もって決めます。',
 '<strong>2 ベランダの防水工事</strong>：各お部屋のベランダに置かれた室外機を動かします。ベランダはお部屋から出入りする場所のため、入居者様のご都合に合わせて日程を組みます。',
 '<strong>3 共用廊下の長尺シート・側溝の防水</strong>：共用廊下に室外機や洗濯機が置かれている建物では、長尺シートを張り替えるときや、廊下の端の側溝を防水するときに、これらを動かします。']))
c.append(P.format('このほか、外壁塗装で室外機のすぐ後ろの壁を塗るときも、室外機を少し動かすことがあります。防水の工法の選び方は'+L('kyoyoubu-okujo-veranda-bousui-handan-hiyou/','共用部（屋上・ベランダ）の防水の劣化と補修・改修の判断')+'で解説しています。'))
c.append(H2.format(sp('「上げ下げ」と','「脱着」の違い')))
c.append(fig('ageoroshi-dacchaku-zu.svg',alt2,'Aは配管をつないだまま室外機を動かす方法、Bは配管を外して取り外す方法です。点線は室外機の元の位置です。'))
c.append(li([
 '<strong>A 上げ下げ（移動）</strong>：配管と電線をつないだまま、室外機を少し持ち上げたり横にずらしたりして、その下の床を施工します。室外機を片側に寄せて空いた所を施工し、乾いてから室外機を戻して残りを施工する、という順で進めることもあります。配管を傷めない範囲で動かすため、動かせる距離には限りがあります。',
 '<strong>B 脱着（取り外し）</strong>：配管を外して室外機を取り外し、工事の後に付け直します。エアコンの配管の中のガス（冷媒）を扱うため、エアコンの専門業者の作業になることが多く、上げ下げより手間と費用がかかりやすい方法です。']))
c.append(P.format('丸巧の過去の見積もりでも、屋上防水や共用廊下の長尺シート工事では「室外機上げ下げ」を台数で見積もり、配管を外す脱着は別に扱っていたものがあります。配管が短く動かせない室外機や、古くて動かすと傷めるおそれがある室外機では、脱着にするか、まわりだけを施工するかを現地で決めます。'))
c.append(H2.format(sp('工事の前に','確かめたいこと')))
c.append(fig('kadai-tashikame-zu.svg',alt3,'架台に載った室外機を横から見た図です。英字は下の説明と対応しています。茶色の点はサビです。'))
c.append(li([
 '<strong>A 配管・電線の動かせる長さ</strong>：壁から室外機までの配管や電線に余裕がないと、上げ下げで引っ張られて傷むことがあります。どこまで動かせるかは、業者が現地で確かめます。オーナー様や入居者様ご自身で、室外機を持ち上げたり動かしたりしないでください。',
 '<strong>B 台のブロックのまわりの防水</strong>：室外機や架台の脚の下にブロックが置かれている場合は、そのまわりの防水の納まりも工事の中で処理します。見積書では「ピンコロ（小さなブロック）の防水処理」のような項目で書かれることがあります。',
 '<strong>C 架台のサビ・ぐらつき</strong>：鉄の架台は、サビが進むと脚がやせてぐらつくことがあります。室外機を動かす機会に、サビを落としてサビ止めを塗り直すか、傷みが大きければ補修や交換を考えます。']))
c.append(P.format('屋上の架台や設備の台のサビについては、'+L('okujo-kadai-tarappu-sabi-fushoku-hoshu/','屋上の架台・タラップ・点検用階段のサビと腐食')+'で解説しています。'))
c.append(H2.format(sp('見積書で','確かめたいこと')))
c.append(P.format('室外機の上げ下げは、動かす台数で見積もることが多い作業です。現地ですべての室外機を数えられないときは、「各室1台として」のように見込みの台数で見積もることもあります。'))
c.append(li([
 '動かす室外機の台数と、その数え方（見込みの台数か、数えた台数か）',
 '台数が見込みと違ったときに、実際の台数で精算するか',
 '共用廊下に洗濯機がある場合、洗濯機の移動も含むか',
 '配管を外す脱着が要る室外機があるか、その作業を誰が行うか',
 '架台の塗装や、台のブロックのまわりの防水を含むか']))
c.append(P.format('見積書に室外機の項目が見当たらないときは、別の見積もりになっているのか、室外機を動かさない計画なのかを確かめてください。見積書の見方は'+L('kyoyoubu-aimitsu-mitsumori-mikata/','共用部修繕の相見積もりの取り方・見積書の見方')+'で解説しています。'))
c.append(H2.format(sp('入居者様への','お知らせ')))
c.append(P.format('室外機は、それぞれのお部屋のエアコンにつながっています。室外機を動かす間はエアコンを止めていただくことがあるため、次のことを前もってお知らせします。'))
c.append(li([
 '室外機を動かす日と時間帯、エアコンを止めていただく時間の目安',
 'ベランダの室外機を動かす場合は、ベランダに入らせていただく日時と、ご不在のときの扱い',
 '防水材が乾くまで、ベランダや屋上、廊下の一部に立ち入れない時間があること']))
c.append(P.format('夏や冬のようにエアコンを毎日使う時期は、止めていただく時間をできるだけ短くするように工事の順番を考えます。工事中のお知らせの進め方は'+L('kyoyoubu-koji-nyukyosha-hairyo/','共用部修繕の工事中の入居者様への配慮と通行確保')+'にまとめています。'))
faq=[('室外機を動かしている間、エアコンは使えますか？','動かしている間は止めていただくことがあります。ずらした位置のまま運転してよいかは室外機の状態や置き方で変わるため、工事の前に業者に確かめてください。止めていただく時間は、台数や工事の進め方によって変わります。'),
('入居者様がご不在の日でも作業できますか？','屋上や共用廊下に置かれた室外機は、ご不在でも作業できることがあります。ベランダの室外機は、お部屋を通って出入りすることが多く、入居者様のご了承と日程の調整が要ります。エアコンを止めていただくお願いは、どの場所でも前もってお伝えします。'),
('室外機が古い場合はどうすればよいですか？','古い室外機は、動かしたときに配管の継ぎ目などを傷めるおそれがあります。エアコンの入れ替えを考えている場合は、防水工事や長尺シートの工事の前に入れ替えておくと、新しい室外機を動かさずに済むこともあります。どちらを先にするかは、工事の時期とあわせてご相談ください。')]
c.append(H2.format(sp('よくある質問')))
for q,a in faq:
    c.append(H3.format(sp('Q. '+q)) )
    c.append(P.format(a))
c.append(H2.format(sp('関連ページ')))
c.append(li([L('apartment-common-area-repair','アパート・マンション共用部の修繕'),L('kyoyoubu-okujo-veranda-bousui-handan-hiyou/','共用部（屋上・ベランダ）の防水の劣化と補修・改修の判断'),L('kyoyoubu-sokou-haisui-drain-tsumari-hoshu/','共用部の側溝・排水溝・ドレンの詰まり'),L('chintai-kyoyoubu-shuzen-hiyou-yusen-handan/','賃貸アパート・マンション共用部の修繕｜費用の目安・優先順位')]))
c.append('<div style="margin:2em 0 1em;padding:1.2em 1em;border:2px solid #1d75a8;border-radius:8px;background:#f3f8fc;text-align:center;"><p style="margin:0 0 0.6em;font-weight:bold;line-height:1.7;color:#1d75a8;"><span style="display:inline-block;">室外機が置かれた屋上・ベランダの工事も、</span><span style="display:inline-block;">写真1枚からご相談ください</span></p><p style="margin:0 0 0.9em;line-height:1.7;font-size:0.95em;">共用部修繕の丸巧が、東京都・神奈川県・埼玉県・千葉県のマンション・アパートで、室外機の台数や置き方を拝見し、上げ下げで進められるか、架台の補修が要るかを確かめて、入居者様へのお知らせを含めた工事の進め方をご提案します。</p><p style="margin:0 0 0.6em;"><a href="https://page.line.me/brb5261n?openQrModal=true" style="display:block;padding:0.8em;background:#06c755;color:#fff;border-radius:6px;text-decoration:none;font-weight:bold;">LINEで写真を送って相談する</a></p><p style="margin:0 0 0.6em;"><a href="tel:0120779103" style="display:block;padding:0.8em;background:#e06a00;color:#fff;border-radius:6px;text-decoration:none;font-weight:bold;">電話で相談する 0120-779-103</a></p><p style="margin:0;"><a href="https://maru-kou.jp/contact/" style="display:block;padding:0.8em;background:#1d75a8;color:#fff;border-radius:6px;text-decoration:none;font-weight:bold;">お問い合わせフォーム</a></p></div>')
c.append('</div>')
html='\n'.join(c)
ID='marukou-20270102'
art={'id':ID,'site':'marukou','title':'防水工事・長尺シート工事のときのエアコン室外機の上げ下げ｜脱着との違いと見積書・入居者様へのお知らせ【共用部】',
'slug':'bousui-nagashaku-koji-shitsugaiki-ageoroshi','status':'publish','categories':['共用部・症状解説'],
'excerpt':'屋上やベランダの防水工事、共用廊下の長尺シートの張り替えでは、床に置かれたエアコンの室外機を動かして、その下まで施工することがあります。配管をつないだまま動かす「上げ下げ」と、配管を外す「脱着」の違い、工事の前に確かめたい配管・台のブロック・架台、見積書の台数の数え方、入居者様へのお知らせをオーナー・管理会社向けにまとめました。',
'content_html':html,
'images':[{'url':f'articles/{ID}/{fn}','filename':fn,'featured':False,'alt':a} for fn,a in [('shitsugaiki-basho-zu.svg',alt1),('ageoroshi-dacchaku-zu.svg',alt2),('kadai-tashikame-zu.svg',alt3)]]}
json.dump(art,open('article.json','w'),ensure_ascii=False,indent=1)
open('/home/claude/work/preview.html','w').write('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0;padding:12px;font-family:sans-serif">'+html.replace('{{IMG:','marukou-20270102/').replace('}}','')+'</body></html>')
print(len(html))
