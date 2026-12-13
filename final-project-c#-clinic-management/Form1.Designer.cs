namespace Klinik_Operasyon
{
    partial class Form1
    {
        /// <summary>
        ///  Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        ///  Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        ///  Required method for Designer support - do not modify
        ///  the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            label1 = new Label();
            label2 = new Label();
            label3 = new Label();
            textBox1 = new TextBox();
            textBox2 = new TextBox();
            buttongrs = new Button();
            SuspendLayout();
            // 
            // label1
            // 
            label1.AutoSize = true;
            label1.Font = new Font("Algerian", 36F, FontStyle.Italic, GraphicsUnit.Point, 0);
            label1.Location = new Point(474, 244);
            label1.Name = "label1";
            label1.Size = new Size(391, 66);
            label1.TabIndex = 0;
            label1.Text = "HOŞGELDİNİZ";
            label1.Click += label1_Click;
            // 
            // label2
            // 
            label2.AutoSize = true;
            label2.Font = new Font("Segoe UI", 13.8F);
            label2.Location = new Point(455, 349);
            label2.Name = "label2";
            label2.Size = new Size(172, 31);
            label2.TabIndex = 1;
            label2.Text = "KULLANICI ADI:";
            // 
            // label3
            // 
            label3.AutoSize = true;
            label3.Font = new Font("Segoe UI", 13.8F);
            label3.Location = new Point(553, 409);
            label3.Name = "label3";
            label3.Size = new Size(74, 31);
            label3.TabIndex = 2;
            label3.Text = "ŞİFRE:";
            // 
            // textBox1
            // 
            textBox1.Font = new Font("Segoe UI", 13.8F);
            textBox1.Location = new Point(633, 349);
            textBox1.Name = "textBox1";
            textBox1.Size = new Size(208, 38);
            textBox1.TabIndex = 3;
            // 
            // textBox2
            // 
            textBox2.Font = new Font("Segoe UI", 13.8F);
            textBox2.Location = new Point(633, 406);
            textBox2.Name = "textBox2";
            textBox2.Size = new Size(208, 38);
            textBox2.TabIndex = 4;
            // 
            // buttongrs
            // 
            buttongrs.BackColor = Color.Transparent;
            buttongrs.Location = new Point(598, 485);
            buttongrs.Name = "buttongrs";
            buttongrs.Size = new Size(94, 56);
            buttongrs.TabIndex = 5;
            buttongrs.Text = "giriş yap";
            buttongrs.UseVisualStyleBackColor = false;
            buttongrs.Click += buttongrs_Click_1;
            // 
            // Form1
            // 
            AutoScaleDimensions = new SizeF(8F, 20F);
            AutoScaleMode = AutoScaleMode.Font;
            BackColor = SystemColors.ActiveCaption;
            ClientSize = new Size(1420, 777);
            Controls.Add(buttongrs);
            Controls.Add(textBox2);
            Controls.Add(textBox1);
            Controls.Add(label3);
            Controls.Add(label2);
            Controls.Add(label1);
            Name = "Form1";
            Text = "Form1";
            Load += Form1_Load;
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private Label label1;
        private Label label2;
        private Label label3;
        private TextBox textBox1;
        private TextBox textBox2;
        private Button buttongrs;
    }
}
