using System;
using System.Collections.Generic;
using System.Windows.Forms;

namespace Klinik_Operasyon
{
    public partial class Form3 : Form
    {
        // HAFIZA: Hastaların kaybolmaması için burada tutuyoruz
        public static List<string[]> hastaListesi = new List<string[]>();

        // YENİ EKLENEN HAFIZA: Form4'ten gelen notun kaybolmaması için tutuyoruz
        public static string hastaNotu = "";

        // Form1'den (Giriş) doktor olarak gelindiğinde çalışır
        public Form3()
        {
            InitializeComponent();
        }

        // Doktor ekranı açıldığı anda çalışır (Tasarım ekranından bu metoda bağlanmayı unutmayın!)
        private void Form3_Load(object sender, EventArgs e)
        {
            dataGridView1.Rows.Clear(); // Önce tabloyu temizle

            // Hafızaya eklenen tüm hastaları tabloya yazdır
            foreach (var hasta in hastaListesi)
            {
                dataGridView1.Rows.Add(hasta[0], hasta[1], hasta[2]);
            }

            // YENİ EKLENEN KOD: Hafızadaki yazıyı richTextBox2'ye yazdır
            richTextBox2.Text = hastaNotu;
        }

        // Arka planda açık kalmayı engeller
        private void Form3_FormClosed(object sender, FormClosedEventArgs e)
        {
            Application.Exit();
        }
    }
}