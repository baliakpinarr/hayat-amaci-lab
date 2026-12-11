# Hayat Amacı Lab

[Hayat Amacını Keşfet](https://hayatamacinikesfet.com/) bağlamında yaşam yönü ve değerlerle uyumlu hedefler için Türkçe çalışma sayfaları ve yeniden üretilebilir pilot analiz araçları.

İlk sürüm, sitenin hedef belirleme, eyleme geçme ve gözden geçirme adımlarını bir haftalık küçük bir davranış deneyiyle birleştirir. Çalışma sayfası eğitim amaçlıdır. Pilotun 0–10 sorusu bu proje için oluşturulmuş tek maddelik bir geri bildirim sorusudur. Psikometrik geçerliği ve etkililik sonuçları henüz değerlendirilmemiştir.

## Başlangıç

- [Bir haftalık çalışma sayfası](docs/calisma-sayfasi.md)
- [Araştırma dayanağı ve pilot protokolü](docs/pilot.md)
- [Altı aylık açık kaynak geliştirme planı](docs/yol-haritasi.md)

Python 3.11 veya üzeriyle, ek paket kurmadan sentetik örneği çalıştırın.

```sh
python analyze.py examples/synthetic.csv
python -m unittest discover -s tests -v
```

Örnek çıktıdaki ortalama değişim +1,33 puandır. Dört sentetik kayıttan üçü eşleşmiş ölçüme sahiptir. Araç eksik çiftleri sayar ve ortalamayı yalnızca eşleşmiş çiftlerden hesaplar. Varsayılan çalıştırmada dosya yerelde okunur ve özet terminale yazılır.

## Katkı ve lisans

Kodu, testleri, çeviri veya erişilebilirlik önerilerini GitHub üzerinden paylaşabilirsiniz. İçerik değişikliklerinde hedef kitleyi ve bilimsel iddialar için kaynağı belirtin. Örnekler için sentetik veri kullanın. Kişisel günlükler ve katılımcı verileri kamusal issue veya pull request içeriklerine dahil edilmemelidir.

Bu depoda üretilen kod ve metinler [Apache-2.0](LICENSE) lisansıyla paylaşılır. Atıf verilen üçüncü taraf eserlerin hakları kendi sahiplerine aittir.
