using System;
using System.Windows.Forms;

namespace Klinik_Operasyon
{
    public partial class Form4 : Form
    {
        public Form4()
        {
            InitializeComponent();
        }

        // KAYDET BUTONU (Eski adıyla doktora git butonu)
        private void butongo_Click(object sender, EventArgs e)
        {
            string tc = textBoxTTC.Text;
            string tansiyon = textBoxTANSİYON.Text;
            string ates = textBoxATES.Text;

            if (string.IsNullOrWhiteSpace(tc))
            {
                MessageBox.Show("TC giriniz.");
                return;
            }

            // DÜZELTME: Doktor formunu açma, veriyi doğrudan hafızaya kaydet!
            Form3.hastaListesi.Add(new string[] { tc, tansiyon, ates });

            // YENİ EKLENEN KOD: richTextBox1'deki yazıyı Form3'e gönder
            Form3.hastaNotu = richTextBox1.Text;

            MessageBox.Show("Hasta sisteme başarıyla kaydedildi!");

            // Yeni hasta girmek kolay olsun diye kutuların içini temizle
            textBoxTTC.Clear();
            textBoxTANSİYON.Clear();
            textBoxATES.Clear();
            richTextBox1.Clear(); // Gönderdikten sonra kutuyu temizlemek isterseniz
        }

        // ÇIKIŞ BUTONU
        private void buttoncıkıs1_Click(object sender, EventArgs e)
        {
            Form1 d = new Form1();
            d.Show();
            this.Hide();
        }

        private void Form4_Load(object sender, EventArgs e)
        {
        }

        // Arka planda açık kalmayı engeller
        private void Form4_FormClosed(object sender, FormClosedEventArgs e)
        {
            Application.Exit();
        }

        private void buttongo_Click(object sender, EventArgs e)
        {
            string tc = textBoxTTC.Text;
            string tansiyon = textBoxTANSİYON.Text;
            string ates = textBoxATES.Text;

            if (string.IsNullOrWhiteSpace(tc))
            {
                MessageBox.Show("TC giriniz.");
                return;
            }

            // DÜZELTME: Doktor formunu açma, veriyi doğrudan hafızaya kaydet!
            Form3.hastaListesi.Add(new string[] { tc, tansiyon, ates });

            // YENİ EKLENEN KOD: richTextBox1'deki yazıyı Form3'e gönder
            Form3.hastaNotu = richTextBox1.Text;

            MessageBox.Show("Hasta sisteme başarıyla kaydedildi!");

            // Yeni hasta girmek kolay olsun diye kutuların içini temizle
            textBoxTTC.Clear();
            textBoxTANSİYON.Clear();
            textBoxATES.Clear();
            richTextBox1.Clear(); // Gönderdikten sonra kutuyu temizlemek isterseniz
        }
    }
}