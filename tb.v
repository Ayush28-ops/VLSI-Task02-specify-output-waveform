`timescale 1ns/1ps

module controller_tb;
    reg clk;
    reg reset;
    reg enable;
    reg input_a;
    reg input_b;
    wire y;

    // Combinational logic specification
    assign y = (~reset) & enable & input_a & input_b;

    integer i;
    reg expected_y;

    initial clk = 0;
    always #5 clk = ~clk;

    initial begin
        $dumpfile("wave.vcd");
        $dumpvars(0, controller_tb);

        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i[3:0];
            expected_y = (~reset) & enable & input_a & input_b;
            #10;
            $display("T%02d expected=%b observed=%b %s", i+1, expected_y, y, (y === expected_y) ? "PASS" : "FAIL");
        end

        $finish;
    end
endmodule
