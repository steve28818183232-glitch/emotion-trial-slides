---
theme: default
title: 情緒解壓縮｜研發我的高品質情緒釋放產品
colorSchema: light
aspectRatio: 16/9
canvasWidth: 1280
transition: fade
routerMode: hash
fonts:
  provider: none
drawings:
  enabled: false
download: false
layout: default
---
<div class="pg cover">
<div class="lab">情緒科學實驗室 · 八年級綜合活動</div>
<h1>情緒解壓縮<br>研發我的高品質<br>「<span>情緒釋放產品</span>」</h1>
<p class="small">設計者：游明澤</p>
<svg class="bottle" viewBox="0 0 200 260" aria-hidden="true">
<rect x="70" y="10" width="60" height="34" rx="8" fill="#1f2a44"/>
<rect x="40" y="44" width="120" height="200" rx="26" fill="#fff" stroke="#1f2a44" stroke-width="8"/>
<rect x="48" y="130" width="104" height="106" rx="18" fill="#7fe0d2"/>
<rect x="58" y="86" width="84" height="34" rx="8" fill="#f2a516"/>
<text x="100" y="110" text-anchor="middle" style="font-size:20px;font-weight:900" fill="#1f2a44">2.0</text>
<circle cx="78" cy="170" r="8" fill="#fff" opacity=".7"/><circle cx="118" cy="196" r="12" fill="#fff" opacity=".6"/>
</svg>
</div>

<!--
開場。今天我們要變身研發人員，研發一個「高品質」的情緒釋放產品。
-->

---

<div class="pg">
<div class="phase">準備活動 <b>0.5 分</b></div>
<span class="kicker">情境</span>
<h2>八年級的小安，這週超倒楣……</h2>
<div class="evt" v-click="1"><div class="ic">📝</div><div>考卷分數比預期低很多</div></div>
<div class="evt" v-click="2"><div class="ic">🏠</div><div>回家被拿來跟別人比</div></div>
<div class="evt" v-click="3"><div class="ic">💬</div><div>睡前又收到朋友誤會的訊息，心裡很悶、睡不著</div></div>
<div v-click="4">
<div class="q">如果你是小安，現在的情緒溫度大概幾度？用手指比出來！</div>
<div class="scale">
<div style="background:#2bb3a3">0</div><div style="background:#46b89a">1</div><div style="background:#68bd8c">2</div><div style="background:#8fc27c">3</div><div style="background:#b4c46c">4</div><div style="background:#d7c25c">5</div><div style="background:#f2b44c">6</div><div style="background:#f3994a">7</div><div style="background:#ee7c45">8</div><div style="background:#e6633f">9</div><div style="background:#d9463a">10</div>
</div>
<div class="scale-l"><span>0 度＝很平靜</span><span>10 度＝快爆炸</span></div>
</div>
</div>

<!--
教師說故事：「八年級的小安這週超倒楣：考卷分數比預期低很多，回家被拿來跟別人比，睡前又收到朋友誤會的訊息。小安躺在床上，心裡很悶、睡不著。」提問：「如果你是小安，現在的情緒溫度0到10度，大概幾度？」請學生用手指比出。
-->

---

<div class="pg">
<div class="phase">準備活動 <b>1 分</b></div>
<div class="row">
<div class="phone"><div class="scr">
<div class="meta">🔍 心情不好怎麼辦</div>
<div class="vid"><div>🔥 爆紅影片</div><div class="play">▶</div><div>心情差？搥枕頭、對著枕頭大叫，發洩完就舒服了！</div></div>
<div class="meta">👍 52 萬　💬 3,281　↗ 分享</div>
</div></div>
<div class="col">
<span class="kicker">搜尋結果</span>
<h2>照做之前，你會問什麼？</h2>
<div v-click="1"><Timer :sec="60" :at="1" label="自由提問" /></div>
<p class="small" style="margin-top:.6em" v-click="2">黑板上的問題，可以分成哪幾類？</p>
<div class="ask">
<div class="card amber pop" v-click="3">有沒有證據？<small>真的有效嗎？</small></div>
<div class="card amber pop" v-click="4">安不安全？<small>會不會打到人？</small></div>
<div class="card amber pop" v-click="5">適不適合我？<small>在學校能用嗎？</small></div>
<div class="card amber pop" v-click="6">怎麼使用？<small>要搥多久？</small></div>
</div>
<p class="big" style="margin-top:.5em;color:#8a5a00" v-click="7">＝ 品管四問 ✔</p>
</div>
</div>
</div>

<!--
「小安上網搜尋『心情不好怎麼辦』，跳出一支爆紅影片……如果是你，照著做之前會想問什麼？」學生自由提問，教師只記錄在黑板、不回答。（按一下開始 1 分鐘倒數）
預期提問：真的有效嗎？會不會越搥越氣、打到人？在學校可以用嗎？要搥多久？
請學生歸納分類、命名後，再逐一揭曉四類：有沒有證據、安不安全、適不適合我、怎麼使用＝品管四問。
-->

---

<div class="pg">
<div class="phase">準備活動 <b>1 分</b></div>
<span class="kicker">檢驗報告</span>
<h2>「發洩就好」可信嗎？</h2>
<div class="q">如果你是科學家，要怎麼做實驗，才能回答「搥了有沒有比較不氣」？</div>
<div class="row" style="margin-top:.4em" v-click="1">
<div class="col card hot grp"><div class="who">🥊</div><b>被激怒後 → 搥沙包</b></div>
<div class="col card cool grp"><div class="who">🪑</div><b>被激怒後 → 安靜坐著</b></div>
<div class="col" v-click="2">
<div class="small" style="text-align:center">之後誰比較有攻擊性？</div>
<div class="bar-wrap"><div class="bar" style="height:160px;background:var(--hot)">搥沙包<br>較高</div><div class="bar" style="height:80px;background:var(--cool)">坐著<br>較低</div></div>
</div>
</div>
<p class="quote" style="margin-top:.5em" v-click="3">「用發洩來消氣，就像用汽油滅火。」<span class="cite">（Bushman, 2002）</span></p>
<p  style="font-weight:800" v-click="4">那到底什麼方法才有效？→ 進實驗室找答案！🧪</p>
</div>

<!--
追問：「如果你是科學家，要怎麼做實驗？」請 1 位學生提出設計（預期：一群生氣的人搥東西、另一群安靜坐著，再比較誰比較氣）。
公布：「真的有科學家這樣做！」受試者被激怒後，一組搥沙包、一組安靜坐著，結果搥沙包的人更有攻擊性。
轉折：「黑板上還有一個問題沒被回答——那到底什麼方法才有效？我們進實驗室找答案，幫小安、也幫自己研發高品質的情緒釋放產品！」
-->

---

<div class="pg">
<div class="phase">發展活動（一） <b>1.5 分</b></div>
<span class="kicker">情緒科學實驗室</span>
<h2>兩個科學發現</h2>
<div class="row" style="margin-top:.3em">
<div class="col card cool" v-click="1">
<span class="tag cool">發現 1</span>
<h3 style="margin-top:.4em">降溫型 勝過 加熱型</h3>
<p class="small">情緒溫度＝身體的「激發程度」：<br>心跳加快、呼吸變急、肌肉緊繃</p>
<p style="font-size:.8em">✅ 慢呼吸、放鬆、暫停離開現場 → 有效減少憤怒<br>❌ 激烈發洩 → 沒有效果</p>
<p class="cite">統整 154 篇研究（Kjærvik &amp; Bushman, 2024）</p>
</div>
<div class="col card amber" v-click="2">
<span class="tag amber">發現 2</span>
<h3 style="margin-top:.4em">說出名字，就能降溫</h3>
<p style="font-size:.8em">把情緒用文字說出來，大腦的警報器「杏仁核」反應會下降。</p>
<p class="big" style="margin-top:.6em">叫得出名字，<br>就能降溫 🏷️</p>
<p class="cite">（Lieberman et al., 2007）</p>
</div>
</div>
</div>

<!--
發現1：情緒溫度其實是身體的「激發程度」。統整154篇研究發現，讓身體降溫的方法能有效減少憤怒，激烈發洩則沒有效果。
發現2：把情緒用文字說出來，大腦的警報器杏仁核反應會下降——「叫得出名字，就能降溫」。
-->

---

<div class="pg">
<div class="phase">發展活動（一） <b>1 分</b></div>
<div class="row" style="align-items:center">
<div class="col">
<span class="kicker">全班產品試用</span>
<h2>30 秒循環嘆息＋情緒命名</h2>
<ol class="steps" style="font-size:.85em">
<li>用<b>鼻子</b>吸一口氣</li>
<li>再<b>補吸</b>一小口</li>
<li>用<b>嘴巴</b>慢慢、長長地吐氣</li>
</ol>
<p class="small">吐氣比吸氣長，能幫身體踩煞車（Balban et al., 2023；屬初步研究）</p>
<p class="q" v-click="2">在心裡說：「我現在感到＿＿＿」</p>
<p class="q" style="background:var(--cool-l);border-color:var(--cool)" v-click="3">試用之後，情緒溫度降了幾度？用手指比！</p>
</div>
<div v-click="1" style="flex:none"><Breath :at="1" /></div>
</div>
</div>

<!--
教師示範：「用鼻子吸一口氣，再補吸一小口，接著用嘴巴慢慢、長長地吐氣」，全班跟著圓圈重複 3 次（下一步按下去，圓圈就開始；按 T 可以重來）。
再請學生在心裡說出「我現在感到＿＿」。提問：「試用之後，你的情緒溫度降了幾度？」
-->

---

<div class="pg">
<div class="phase">發展活動（一） <b>1 分</b></div>
<span class="kicker">快速分類</span>
<h2>用品管四問，判斷 3 種原料</h2>
<div class="ing">
<div class="card"><div class="em">🥊</div><div class="nm">搥打抱枕</div>
<div class="res" v-click="1"><span class="tag hot">加熱型</span><p>可能越發洩越生氣</p></div></div>
<div class="card"><div class="em">🌬️</div><div class="nm">深呼吸慢慢吐氣</div>
<div class="res" v-click="2"><span class="tag cool">降溫型</span><p>降低身體激發</p></div></div>
<div class="card"><div class="em">🗣️</div><div class="nm">跟好朋友抱怨</div>
<div class="res" v-click="3"><span class="tag amber">看情境</span><p>反覆抱怨同一件事與憂鬱、焦慮有關<br>→ 升級：說完後一起做點別的事<br>（Rose, 2002）</p></div></div>
</div>
<div class="row" style="margin-top:22px;align-items:center" v-click="4">
<div class="q" style="flex:none">那乾脆忍住呢？</div>
<p style="font-size:.78em">習慣壓抑情緒的人，幸福感和人際關係都比較差 <span class="cite">（Gross &amp; John, 2003）</span></p>
</div>
<p class="big" style="text-align:center;margin-top:.4em" v-click="5">忍著❌　發洩❌　<span style="color:var(--cool)">降溫＋說出來 ✅</span></p>
</div>

<!--
出示 3 張卡，請學生用品管四問判斷，再逐張揭曉：搥打抱枕＝加熱型；深呼吸慢慢吐氣＝降溫型；跟好朋友抱怨＝看情境，可升級為「說完後一起做點別的事」。
追問：「那乾脆忍住呢？」研究發現習慣壓抑情緒的人，幸福感和人際關係都比較差。
「忍著不是好產品，發洩也不是；降溫＋說出來才是高品質成分。」
-->

---

<div class="pg">
<div class="phase">發展活動（一） <b>0.5 分</b></div>
<span class="kicker">品質標準</span>
<h2>高品質產品的四項標準</h2>
<div class="std">
<div class="card pop" v-click="1"><div class="n">1</div><div><h3 style="margin:0">成分安全</h3><p style="font-size:.7em">不傷害自己、不傷害別人、不破壞物品</p><p class="from">← 安不安全？</p></div></div>
<div class="card pop" v-click="2"><div class="n">2</div><div><h3 style="margin:0">成分有效</h3><p style="font-size:.7em">選有科學證據的降溫型</p><p class="from">← 有沒有證據？</p></div></div>
<div class="card pop" v-click="3"><div class="n">3</div><div><h3 style="margin:0">標示情境</h3><p style="font-size:.7em">在哪裡、什麼時候用</p><p class="from">← 適不適合我？</p></div></div>
<div class="card pop" v-click="4"><div class="n">4</div><div><h3 style="margin:0">說明清楚</h3><p style="font-size:.7em">具體步驟，可以試用</p><p class="from">← 怎麼使用？</p></div></div>
</div>
</div>

<!--
對照黑板上的「品管四問」，統整高品質產品四項標準：成分安全、成分有效、標示情境、說明清楚。
-->

---

<div class="pg">
<div class="phase">發展活動（二） <b>0.5＋2.5 分</b></div>
<span class="kicker">研發任務</span>
<h2>研發我的「教室 1 分鐘型」情緒急救卡</h2>
<div class="row">
<div class="col">
<div class="label">
<h3 style="margin:0">三秒冷靜噴霧（幫小安研發）</h3>
<dl>
<dt>步驟</dt><dd>① 在心裡說「我現在很煩躁」<br>② 吸兩口氣、長吐氣 3 次<br>③ 握拳 5 秒再放開</dd>
<dt>適用</dt><dd>教室</dd>
<dt>預期</dt><dd>9 度 → 6 度</dd>
</dl>
</div>
</div>
<div class="col">
<h3>隨身卡要填：</h3>
<ul class="fields">
<li>產品名稱</li>
<li>適用情緒（幫情緒命名）</li>
<li>使用步驟（動作、次數或秒數）</li>
<li>適用情境（在教室真的做得到）</li>
<li>預期效果（使用前＿度 → 使用後＿度）</li>
</ul>
<div v-click="1"><Timer :sec="150" :at="1" label="研發 1.0" /></div>
</div>
</div>
</div>

<!--
任務說明與教師示例（0.5分）：教師示例「三秒冷靜噴霧」。
產品研發1.0版（2.5分）：學生在「情緒急救隨身卡」填寫產品名稱、適用情緒、使用步驟、適用情境、預期效果。按一下開始 2:30 倒數。
-->

---

<div class="pg">
<div class="phase">發展活動（二） <b>2.5 分</b></div>
<span class="kicker">品管檢驗</span>
<h2>交換檢驗 → 改版 2.0</h2>
<div class="row">
<div class="col card amber">
<h3>① 跟鄰座交換隨身卡</h3>
<p style="font-size:.8em">用「高品質產品檢核表」四項逐一打勾<br>☐ 成分安全　☐ 成分有效<br>☐ 標示情境　☐ 說明清楚</p>
<p style="font-size:.8em">寫下 <b>1 個升級建議</b></p>
<div v-click="1"><Timer :sec="90" :at="1" label="品管檢驗" /></div>
</div>
<div class="col card cool">
<h3>② 拿回自己的卡</h3>
<p style="font-size:.8em">依照建議修改，完成 <b>2.0 版</b></p>
<div v-click="2"><Timer :sec="60" :at="2" label="改版 2.0" /></div>
</div>
</div>
<p class="small" style="margin-top:.8em">💡 好的產品都要經過測試和修正，你的產品也要經過品管才能上架。</p>
</div>

<!--
與鄰座交換隨身卡，用檢核表四項逐一打勾，並寫下1個升級建議（按一下開始 1:30）；拿回後依建議修改，完成2.0版（再按一下開始 1:00）。
教師巡視提醒：「好的產品都要經過測試和修正，你的產品也要經過品管才能上架。」
-->

---

<div class="pg">
<div class="phase">綜合活動 <b>3 分</b></div>
<span class="kicker">新品上架</span>
<h2>新品發表會 🎤</h2>
<div class="row" style="align-items:center">
<p class="col" style="font-size:.85em">1 位同學用 30 秒介紹自己的隨身卡<br>台下用「品管四問」提問 1 題</p>
<div v-click="1"><Timer :sec="30" :at="1" label="發表" /></div>
</div>
<div class="card cool" style="margin-top:.5em" v-click="2">
<p style="font-weight:800">下次再看到紓壓產品或方法：先用品管四問檢驗 → 看科學證據 → 看適不適合你 → 試用、改版</p>
<p style="font-size:.8em;margin-top:.4em">有情緒不是你的錯，忍著不是唯一的選擇，發洩也不一定有效。</p>
</div>
<p class="big" style="margin-top:.5em" v-click="3">今天帶走 <span style="color:var(--cool)">2.0 版</span> → 回家試用、記下溫度 → 下次升級 <span style="color:var(--hot)">3.0</span>！</p>
</div>

<!--
新品發表會（1.5分）：邀請1位學生用30秒介紹自己的隨身卡（按一下開始 0:30），台下同學用品管四問向發表者提問1題。
教師統整（1.5分）：「下次小安再看到紓壓產品或方法，就知道要先用品管四問檢驗……今天你帶走的是2.0版隨身卡，回家記得試用、記下溫度變化，下次再升級成3.0！」
-->

