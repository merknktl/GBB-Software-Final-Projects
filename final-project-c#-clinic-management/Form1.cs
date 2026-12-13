namespace Klinik_Operasyon
{
    public partial class Form1 : Form
    {
        public Form1()
        {
            InitializeComponent();
        }

        private void Form1_Load(object sender, EventArgs e)
        {
        }

        private void buttongrs_Click_1(object sender, EventArgs e)
        {
            {
                string kullaniciAdi = textBox1.Text;
                string sifre = textBox2.Text;


            
                if (kullaniciAdi == "danisma" && sifre == "1234")
                {
                    DANISMA d = new DANISMA();
                    d.Show();
                    this.Hide();
                }
                else if (kullaniciAdi== "triyaj" && sifre=="1234")
                {
                    Form4 g = new Form4();
                    g.Show();
                    this.Hide();
                }
                else if(kullaniciAdi== "doktor" && sifre=="1234")
                {
                    Form3 t = new Form3();
                    t.Show();
                    this.Hide();
                }

                else
                {
                    MessageBox.Show("Kullanıcı adı veya şifre hatalı!");
                }
            }
        }

        private void label1_Click(object sender, EventArgs e)
        {

        }
    }
}

