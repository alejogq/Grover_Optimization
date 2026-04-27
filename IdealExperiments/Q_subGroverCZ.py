
from qiskit.circuit import QuantumCircuit
from qiskit.circuit.library import grover_operator
from qiskit.quantum_info import Statevector
# from typing import List, Optional
# import numpy as np
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

import qiskit
import json

####Quantum Substractor

from typing import List, Optional
import numpy as np

from qiskit.circuit import QuantumRegister

# from qiskit.circuit.library.blueprintcircuit import BlueprintCircuit


class Q_subGroverCZ(QuantumCircuit):
    
    Num_1=None#Numeros a sumar
    Num_2=None 
    in_string=''
    
    def __init__(self,
                 num_state_qubits: Optional[int] = None,
                 name: str = 'Q_adder') -> None:

        super().__init__(name=name)
        
        self._num_state_qubits = None
        self.num_state_qubits = num_state_qubits
        
        self._check_configuration      
        
    def print_name(self):
        print(self.name)  
  
        
    @property
    def num_state_qubits(self) -> int:
        """The number of qubits to be summed.
        Returns:
            The number of state qubits.
        """
        return self._num_state_qubits
    

    @num_state_qubits.setter
    def num_state_qubits(self, num_state_qubits: int) -> None:
        """Set the number of state qubits.
        Args:
            num_state_qubits: The new number of state qubits.
        """
        if self._num_state_qubits is None or num_state_qubits != self._num_state_qubits:
            # self._invalidate()
            self._num_state_qubits = num_state_qubits
            self._reset_registers()
           

    def _reset_registers(self):
        if self.num_state_qubits:
            
            aux_1 = QuantumRegister((self.num_state_qubits+1),name= 'aux')
            num_a = QuantumRegister(self.num_state_qubits,name= 'numA')
            num_b = QuantumRegister((self.num_state_qubits),name= 'numB')
            grover = QuantumRegister((1),name= 'Grover')
            
            self.qregs = [aux_1, num_a, num_b,grover]
        else:
            self.qregs = []        
        

    def _check_configuration(self, raise_on_failure=True):
        valid = True
        if self._num_state_qubits is None:
            valid = False
            if raise_on_failure:
                raise AttributeError('Q_Add: The number of state qubits has not been set.')

    
    
    @property
    def in_string(self):
        
        Num_binary_a = '{0:b}'.format(int(self.Num_1))#[::-1]
        Num_binary_b = '{0:b}'.format(int(self.Num_2))#[::-1]
        Grover_bin   = '{0:b}'.format(int(0))
        Grover_bin   = Grover_bin.rjust((1), '0')#rjust((self.num_state_qubits+1), '0')

        if self.Num_1<self.Num_2:
            size=len(Num_binary_b)#número mayor
        else:
            size=len(Num_binary_a)

        aux_size=size+1

        Num_binary_a=Num_binary_a.rjust(size, '0')
        Num_binary_b=Num_binary_b.rjust(size, '0')

        Num_total=Num_binary_a[::-1]+Num_binary_b[::-1]

        Num_total=Num_total.rjust((size*2+aux_size), '0')##((size*2+aux_size), '0') llena de ceros a la derecha, para los aux
        Num_total=Num_total[::-1]#self.in_string=Num_total[::-1]
        Num_total=Grover_bin[::-1]+Num_total
        
        ###### We need to add the Grover aditional gates for doing the calculations, and ignore them


        return Num_total        
               
    def _build(self):
        # super()._build()
        ##Se crea una lista para construir el circuito ya que no se puede 
        ##acceder directamente a los registros: [ aux_1.... : num_a..... : num_b..... ]
        aux_1=self.qubits[:self.num_state_qubits+1]
        num_a=self.qubits[(self.num_state_qubits+1):(self.num_state_qubits*2+1)]
        num_b=self.qubits[(self.num_state_qubits*2+1):(self.num_state_qubits*3+1)]
        # grover = QuantumRegister(int(((y.num_qubits-1)/3+2)),name= 'Grover')
        grover = self.qubits[(self.num_state_qubits*3+1):] #:(self.num_state_qubits*3+2)
        
        # GroverDiff=QuantumCircuit(2,name="Diff Grover")
        # GroverDiff.h([0,1])
        # GroverDiff.z([0,1])
        # GroverDiff.cz(0,1)
        # GroverDiff.h([0,1])


        U_c=QuantumCircuit(4,name="U_c")
        U_c.ccx(1,2,3) 
        U_c.cx(1,2)
        U_c.ccx(0,2,3) 
        
        U_c_dagg=QuantumCircuit(4,name="U_c*")
        U_c_dagg.ccx(0,2,3) 
        U_c_dagg.cx(1,2)
        U_c_dagg.ccx(1,2,3) 
        
        U_s=QuantumCircuit(3,name="U_s")
        U_s.cx(1,2)
        U_s.cx(0,2) 

        U_s_dagg=QuantumCircuit(3,name="U_s*")
        U_s_dagg.cx(0,2) 
        U_s_dagg.cx(1,2)

        
        
        cont=(self.num_state_qubits*2-1-1)
        
        for i in range(0,(self.num_state_qubits-1)):
            self.append(U_s,[aux_1[i],num_a[i],num_b[i]])
            self.append(U_c,[aux_1[i],num_a[i],num_b[i],aux_1[i+1]])             

#         self.barrier()
        self.append(U_s,[aux_1[(self.num_state_qubits-1)],
                           num_a[self.num_state_qubits-1],
                           num_b[self.num_state_qubits-1]])  
        
        self.cx(num_a[(self.num_state_qubits-1)],num_b[(self.num_state_qubits-1)])
#         self.barrier() 

        cont=self.num_state_qubits
       
        for i in range((self.num_state_qubits-1),-1,-1):
           
            self.append(U_c_dagg,[aux_1[cont-1],num_a[i],num_b[i],aux_1[cont]])           
            cont=cont-1
        
        # oracle = QuantumCircuit(4)
        #  oracle.z(0)  # good state = first qubit is |1>

###########
        ## Oracle
        # self.barrier()
        # self.cz(aux_1[(self.num_state_qubits)],grover[0])##Solo se necesita leer el overflow

        ## End Oracle
###########
       
        # for i in range(0,(self.num_state_qubits+1)):
        #     self.z(aux_1[(i)],grover[(i)])

        ###Uncompute

        # self.append(U_c,[aux_1[i],num_a[i],num_b[i],aux_1[i+1]])  
        # self.append(U_s_dagg,[aux_1[i],num_a[i],num_b[i]])

        # self.append(grover_op,[aux_1,num_a,num_b,grover])
        

 