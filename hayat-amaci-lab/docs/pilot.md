# Araştırma dayanağı ve pilot protokolü

Çalışma sayfası üç araştırma hattından yararlanır.

- Kişinin ilgi ve değerleriyle uyumlu hedefler üzerine öz-uyum modeli. Sheldon ve Elliot (1999). [Makale](https://doi.org/10.1037/0022-3514.76.3.482)
- Bir durum ipucuyla davranışı eşleştiren uygulama niyetleri. Gollwitzer (1999). [Makale](https://doi.org/10.1037/0003-066X.54.7.493)
- Müdahale araştırmalarında uygulanabilirlik değerlendirmesi. Bowen ve diğerleri (2009). [Makale](https://doi.org/10.1016/j.amepre.2009.02.002)

## Önerilen pilot

Yetişkin, Türkçe okuyabilen gönüllülerle tek gruplu, yedi günlük bir pilot tasarlanır. Öncelikli soru, çalışmanın gönüllüler tarafından tamamlanabilir olup olmadığıdır. Kayıt açılmadan önce ekip örneklem hedefini, davet yöntemi ve tamamlanma ölçütünü yazılı olarak sabitler. Örnek plan, 20 gönüllü ve en az 14 eksiksiz çift hedefidir. Bu hedef uygulanabilirliğe ilişkin bir çalışma kararıdır.

Başlangıçta ve 7. günde aynı soru sorulur. “Şu anda benim için önemli olan bir sonraki küçük adımı ne kadar net tarif edebiliyorum?” Tam sayı 0 hiç net değil, 10 tamamen net. Alıştırmadan sonra davranışın uygulanıp uygulanmadığı ve varsa kullanım güçlükleri isteğe bağlı toplanır. Açık uçlu cevaplar mevcut analiz aracına girilmez.

Önce eşleşmiş ölçüm oranı, ardından eşleşmiş çiftlerde takip eksi başlangıç farkının ortalaması ve medyanı raporlanır. Eksik ölçüm doldurulmaz. Eksik ölçüm oranı sonuçların yorumuna dahil edilir. Tek gruplu tasarım, öz bildirim ve küçük örneklem nedeniyle değişimden nedensellik çıkarılamaz. Klinik değerlendirme veya bireysel sonuç üretimi bu pilotun kapsamı dışındadır.

## Veri sözlüğü

| Alan | Tanım |
| --- | --- |
| `participant_id` | Pilot için rastgele oluşturulan kimlik |
| `baseline` | Başlangıç cevabı. 0–10 tam sayı veya boş |
| `follow_up` | 7. gün cevabı. 0–10 tam sayı veya boş |

CSV UTF-8 olmalıdır. Her kayıt bir gönüllüyü temsil eder. Pilot başlamadan önce gerekli etik değerlendirme ve veri koruma süreçleri belirlenir. Gönüllü onamı, çekilme süreci, erişim ve saklama süresi protokole yazılır. Kamuya yalnızca anonimleştirilmiş toplu özetler ve sentetik örnekler açılır. Bu depoda gerçek katılımcı verisi bulunmaz.
