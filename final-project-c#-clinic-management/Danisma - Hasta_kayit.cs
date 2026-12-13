using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace Klinik_Operasyon
{
    public partial class DANISMA : Form
    {
        int sira = 1;

        public DANISMA()
        {
            InitializeComponent();
        }

        private void buttonkyd_Click(object sender, EventArgs e)
        {
            string tc = textBoxTC.Text;

            // Boş bırakılmasını engelle
            if (string.IsNullOrWhiteSpace(tc))
            {
                MessageBox.Show("Lütfen TC giriniz.");
                return;
            }

            bool onaylandiMi = false;

            // Girilen TC'nin Doktor (Form3) hafızasında olup olmadığını kontrol et
            foreach (var hasta in Form3.hastaListesi)
            {
                if (hasta[0] == tc) // hasta[0] listemizdeki TC bilgisini tutuyordu
                {
                    onaylandiMi = true;
                    break;
                }
            }
            // Duruma göre tabloya (dataGridView1) yazdırma işlemi
            if (onaylandiMi)
            {
                // Eğer Triyajda aynı TC girilmişse onaylandı olarak yazdır
                dataGridView1.Rows.Add(tc, "ONAYLANDI");
                sira++; // Sıra numarasını başarılı kayıtta bir artır
            }
            else
            {
                // Eğer Triyajda yoksa ekrana hata mesajı ver ve tabloya ekleme
                MessageBox.Show("Kaydedilmedi! Bu TC numarasına ait bir kayıt bulunamadı.", "Hata", MessageBoxButtons.OK, MessageBoxIcon.Error);
            }

            textBoxTC.Clear(); // Bir sonraki işlem için kutuyu temizle
        }
        private void button1_Click(object sender, EventArgs e)
        {
            Form1 d = new Form1();
            d.Show();
            this.Hide();
        }
        private void DANISMA_Load(object sender, EventArgs e)
        {

        }
        // Programın arka planda açık kalmasını engeller
        private void DANISMA_FormClosed(object sender, FormClosedEventArgs e)
        {
            Application.Exit();
        }
    }
}