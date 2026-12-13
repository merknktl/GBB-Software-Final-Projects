namespace Klinik_Operasyon
{
    partial class DANISMA
    {
        /// <summary>
        /// Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        /// Clean up any resources being used.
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
        /// Required method for Designer support - do not modify
        /// the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            panel1 = new Panel();
            button1 = new Button();
            dataGridView1 = new DataGridView();
            textBoxTC = new TextBox();
            label1 = new Label();
            buttonkyd = new Button();
            Column1 = new DataGridViewTextBoxColumn();
            Column3 = new DataGridViewTextBoxColumn();
            Column2 = new DataGridViewTextBoxColumn();
            panel1.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)dataGridView1).BeginInit();
            SuspendLayout();
            // 
            // panel1
            // 
            panel1.BackColor = SystemColors.InactiveCaption;
            panel1.Controls.Add(button1);
            panel1.Location = new Point(0, 0);
            panel1.Name = "panel1";
            panel1.Size = new Size(236, 776);
            panel1.TabIndex = 1;
            // 
            // button1
            // 
            button1.BackColor = Color.FromArgb(224, 224, 224);
            button1.Location = new Point(30, 38);
            button1.Name = "button1";
            button1.Size = new Size(145, 45);
            button1.TabIndex = 0;
            button1.Text = "CIKIS";
            button1.UseVisualStyleBackColor = false;
            button1.Click += button1_Click;
            // 
            // dataGridView1
            // 
            dataGridView1.ColumnHeadersHeightSizeMode = DataGridViewColumnHeadersHeightSizeMode.AutoSize;
            dataGridView1.Columns.AddRange(new DataGridViewColumn[] { Column1, Column3, Column2 });
            dataGridView1.Location = new Point(268, 193);
            dataGridView1.Name = "dataGridView1";
            dataGridView1.RowHeadersWidth = 51;
            dataGridView1.Size = new Size(1106, 473);
            dataGridView1.TabIndex = 2;
            // 
            // textBoxTC
            // 
            textBoxTC.Location = new Point(415, 47);
            textBoxTC.Name = "textBoxTC";
            textBoxTC.Size = new Size(125, 27);
            textBoxTC.TabIndex = 3;
            // 
            // label1
            // 
            label1.AutoSize = true;
            label1.Location = new Point(268, 50);
            label1.Name = "label1";
            label1.Size = new Size(141, 20);
            label1.TabIndex = 4;
            label1.Text = "T.C. Kimlik numarası";
            // 
            // buttonkyd
            // 
            buttonkyd.Location = new Point(762, 133);
            buttonkyd.Name = "buttonkyd";
            buttonkyd.Size = new Size(157, 45);
            buttonkyd.TabIndex = 5;
            buttonkyd.Text = "hasta kaydet";
            buttonkyd.UseVisualStyleBackColor = true;
            buttonkyd.Click += buttonkyd_Click;
            // 
            // Column1
            // 
            Column1.HeaderText = "TC Kimlik no:";
            Column1.MinimumWidth = 6;
            Column1.Name = "Column1";
            Column1.Width = 125;
            // 
            // Column3
            // 
            Column3.HeaderText = "ONAY";
            Column3.MinimumWidth = 6;
            Column3.Name = "Column3";
            Column3.Width = 125;
            // 
            // Column2
            // 
            Column2.HeaderText = "SIRA:";
            Column2.MinimumWidth = 6;
            Column2.Name = "Column2";
            Column2.ToolTipText = "int";
            Column2.Width = 125;
            // 
            // DANISMA
            // 
            AutoScaleDimensions = new SizeF(8F, 20F);
            AutoScaleMode = AutoScaleMode.Font;
            ClientSize = new Size(1436, 781);
            Controls.Add(buttonkyd);
            Controls.Add(label1);
            Controls.Add(textBoxTC);
            Controls.Add(dataGridView1);
            Controls.Add(panel1);
            Name = "DANISMA";
            Text = "Danisma___Hasta_kayit";
            Load += DANISMA_Load;
            panel1.ResumeLayout(false);
            ((System.ComponentModel.ISupportInitialize)dataGridView1).EndInit();
            ResumeLayout(false);
            PerformLayout();
        }

        #endregion

        private Panel panel1;
        private Button button1;
        private DataGridView dataGridView1;
        private TextBox textBoxTC;
        private Label label1;
        private Button buttonkyd;
        private DataGridViewTextBoxColumn Column1;
        private DataGridViewTextBoxColumn Column3;
        private DataGridViewTextBoxColumn Column2;
    }
}